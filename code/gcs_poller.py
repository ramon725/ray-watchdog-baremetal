#!/usr/bin/env python3
# CC 补充实验 · head GCS 轮询器（SOP 附录 A.2，1 s 节拍）
# 运行位置：head(.11)，用 head 的 venv 解释器：
#   ~/ray-cluster/.venv/bin/python gcs_poller.py [输出CSV路径]
# 停止：pkill -f '[g]cs_poller.py'
# 默认输出 /tmp/e_gcs_events.csv（累积追加、跨轮连续；离线按 marks 切片）
# 行: q_start,q_end,iso_utc,status,nodes_json,err
#   q_start/q_end : 查询发起/完成 epoch（采样点取 q_end=实际获得结果时间）
#   status        : OK / ZERO(有效查询但零节点) / TIMEOUT(超预算未返回) /
#                   UNREACHABLE(查询异常) / INIT_FAIL(初始连接失败重试)
#   nodes_json    : [{NodeID, Addr(=NodeManagerAddress), Alive}]；物理 worker 按 Addr 对齐
#   err           : 异常/重连说明（JSON 字符串或 null）
# 设计：查询放后台线程，主循环按 QTIMEOUT 判 TIMEOUT；head 重启致断连时线程内尝试重连，
#       重连结果一并记录，不静默丢段（OBS_MISSING 段由离线分析据 status 识别）。
# P0-E3-02 负结果修复：GCS 不可达时 ray.init 由 C++ 层直接终止进程（"The program will
#       terminate"），Python except 不执行、INIT_FAIL 行永远写不出。故 init/reinit 前先做
#       TCP 预检（gcs_up）：端口拒连即先写 INIT_FAIL/UNREACHABLE 行再按节拍重试，不进 ray.init。
import ray, json, time, datetime, threading, queue, sys, os, socket

OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e_gcs_events.csv"
ADDR = os.environ.get("GCS_ADDR", "192.168.2.11:6379")
PERIOD = float(os.environ.get("GCS_PERIOD", "1.0"))
QTIMEOUT = float(os.environ.get("GCS_QTIMEOUT", "3.0"))


def iso():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def write(f, qs, qe, st, slim, err):
    f.write(f"{qs:.6f},{qe:.6f},{iso()},{st},{json.dumps(slim)},{json.dumps(err)}\n")
    f.flush()


def gcs_up():
    host, port = ADDR.rsplit(":", 1)
    try:
        with socket.create_connection((host, int(port)), timeout=1.0):
            return True
    except OSError:
        return False


req_q, res_q = queue.Queue(), queue.Queue()


def worker():
    while True:
        rid = req_q.get()
        try:
            ns = ray.nodes()
            slim = [{"NodeID": n["NodeID"], "Addr": n["NodeManagerAddress"],
                     "Alive": n["Alive"]} for n in ns]
            res_q.put((rid, "OK" if slim else "ZERO", slim, None))
        except Exception as e:
            msg = repr(e)
            try:
                ray.shutdown()
            except Exception:
                pass
            if gcs_up():
                try:
                    ray.init(address=ADDR, logging_level="ERROR")
                    msg = "reinit-ok; " + msg
                except Exception as e2:
                    msg = "reinit-fail; " + msg + "; " + repr(e2)
            else:
                msg = "gcs-down; " + msg
            res_q.put((rid, "UNREACHABLE", [], msg))


def main():
    f = open(OUT, "a", buffering=1)
    if os.path.getsize(OUT) == 0:
        f.write("q_start,q_end,iso_utc,status,nodes_json,err\n")
        f.flush()
    while True:
        qs = time.time()
        if not gcs_up():
            write(f, qs, time.time(), "INIT_FAIL", [], "gcs tcp unreachable")
            time.sleep(max(0.0, PERIOD - (time.time() - qs)))
            continue
        try:
            ray.init(address=ADDR, logging_level="ERROR")
            break
        except Exception as e:
            write(f, qs, time.time(), "INIT_FAIL", [], repr(e))
            time.sleep(5)
    threading.Thread(target=worker, daemon=True).start()
    rid = 0
    while True:
        try:
            while True:
                res_q.get_nowait()  # 丢弃上一轮超时后迟到的结果
        except queue.Empty:
            pass
        qs = time.time()
        rid += 1
        req_q.put(rid)
        try:
            _, st, slim, err = res_q.get(timeout=QTIMEOUT)
        except queue.Empty:
            st, slim, err = "TIMEOUT", [], f"no result within {QTIMEOUT}s"
        qe = time.time()
        write(f, qs, qe, st, slim, err)
        time.sleep(max(0.0, PERIOD - (time.time() - qs)))


if __name__ == "__main__":
    main()
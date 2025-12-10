import threading
from queue import Queue
import time
import tkinter as tk
from tkinter import messagebox

# ================================
#   ThreadPool (Same Logic)
# ================================

class ThreadPool:
    def __init__(self, num_threads):
        self.tasks = Queue()
        self.stop = False
        self.workers = []
        self.task_count = 0
        self.lock = threading.Lock()

        for i in range(num_threads):
            t = threading.Thread(target=self.worker, daemon=True)
            t.start()
            self.workers.append(t)

    def worker(self):
        while not self.stop:
            task = self.tasks.get()
            if task is None:
                break
            task()
            with self.lock:
                self.task_count -= 1
            self.tasks.task_done()

    def add_task(self, func):
        with self.lock:
            self.task_count += 1
        self.tasks.put(func)

    def shutdown(self):
        self.stop = True
        for _ in self.workers:
            self.tasks.put(None)
        for t in self.workers:
            t.join()


# ================================
#             GUI
# ================================

class GUI:
    def __init__(self, pool):
        self.pool = pool

        self.window = tk.Tk()
        self.window.title("Thread Manager - Version 2 GUI")
        self.window.geometry("420x350")
        self.window.configure(bg="#1e1e1e")

        # ---------- Title ----------
        title = tk.Label(self.window, text="Thread Management Dashboard",
                         font=("Arial", 16, "bold"), fg="white", bg="#1e1e1e")
        title.pack(pady=15)

        # ---------- Task Counter ----------
        self.task_label = tk.Label(self.window, text="Tasks in queue: 0",
                                   font=("Arial", 14), fg="#00FFAA", bg="#1e1e1e")
        self.task_label.pack(pady=5)

        # ---------- Active Threads ----------
        self.thread_label = tk.Label(self.window, text="Active threads: 0",
                                     font=("Arial", 14), fg="#00D0FF", bg="#1e1e1e")
        self.thread_label.pack(pady=5)

        # ---------- Add Task Button ----------
        self.add_btn = tk.Button(self.window, text="Add Task",
                                 font=("Arial", 14), bg="#4CAF50",
                                 fg="white", width=15, command=self.add_task)
        self.add_btn.pack(pady=20)

        # Auto update labels every 500ms
        self.update_gui()

        self.window.protocol("WM_DELETE_WINDOW", self.on_close)

    # Add new task
    def add_task(self):
        self.pool.add_task(lambda: time.sleep(1))
        messagebox.showinfo("Task Added", "Your task has been added to the queue!")

    # Live update GUI
    def update_gui(self):
        self.task_label.config(text=f"Tasks in queue: {self.pool.task_count}")
        self.thread_label.config(text=f"Active threads: {len(self.pool.workers)}")

        self.window.after(500, self.update_gui)

    # Safe shutdown
    def on_close(self):
        self.pool.shutdown()
        self.window.destroy()

    def run(self):
        self.window.mainloop()


# ================================
#           MAIN
# ================================

if __name__ == "__main__":
    pool = ThreadPool(4)   # 4 worker threads
    gui = GUI(pool)
    gui.run()


# v3_skeleton.py
# GUI skeleton for Version 3 (no threadpool logic yet)
import tkinter as tk
from tkinter import scrolledtext, messagebox

class V3Skeleton:
    def __init__(self, root):
        self.root = root
        root.title("ThreadPool GUI — Version 3 (Design Prototype)")
        root.geometry("800x600")

        # Left control panel
        self.left = tk.Frame(root, width=280, bg="#f0f0f0")
        self.left.pack(side="left", fill="y", padx=10, pady=10)

        tk.Label(self.left, text="ThreadPool Controller", font=("Arial", 14, "bold"), bg="#f0f0f0")\
            .pack(pady=(6,12))

        tk.Label(self.left, text="Threads:", bg="#f0f0f0").pack(anchor="w", padx=10)
        self.thread_entry = tk.Entry(self.left, width=10)
        self.thread_entry.insert(0, "4")
        self.thread_entry.pack(padx=10, pady=6)

        self.create_btn = tk.Button(self.left, text="Create Pool", width=20, bg="#4CAF50", fg="white",
                                    command=self.create_pool)
        self.create_btn.pack(padx=10, pady=6)

        self.add_btn = tk.Button(self.left, text="Add Task", width=20, bg="#2196F3", fg="white",
                                 command=self.add_task, state="disabled")
        self.add_btn.pack(padx=10, pady=6)

        self.shutdown_btn = tk.Button(self.left, text="Shutdown", width=20, bg="#f44336", fg="white",
                                      command=self.shutdown_pool, state="disabled")
        self.shutdown_btn.pack(padx=10, pady=6)

        # Status labels
        self.status_pool = tk.Label(self.left, text="Pool Status: Not created", bg="#f0f0f0")
        self.status_pool.pack(padx=10, pady=(20,2))
        self.status_workers = tk.Label(self.left, text="Workers: 0", bg="#f0f0f0")
        self.status_workers.pack(padx=10, pady=2)
        self.status_queued = tk.Label(self.left, text="Queued: 0", bg="#f0f0f0")
        self.status_queued.pack(padx=10, pady=2)

        # Right panel: queue visualization and log
        self.right = tk.Frame(root, bg="#ffffff")
        self.right.pack(side="right", expand=True, fill="both", padx=10, pady=10)

        tk.Label(self.right, text="Task Queue (visual):", font=("Arial", 12)).pack(anchor="nw")
        self.canvas = tk.Canvas(self.right, height=80, bg="#ffffff", highlightthickness=1, highlightbackground="#ddd")
        self.canvas.pack(fill="x", pady=(6,12))

        tk.Label(self.right, text="Live Log:", font=("Arial", 12)).pack(anchor="nw")
        self.log = scrolledtext.ScrolledText(self.right, state="disabled", height=20)
        self.log.pack(fill="both", expand=True, pady=(6,0))

        # Skeleton state (no real pool)
        self.pool_created = False
        self.task_id_counter = 0
        self.visual_items = []  # for queued task rectangles

    # Button handlers (stubs)
    def create_pool(self):
        if self.pool_created:
            messagebox.showinfo("Info", "Pool already created")
            return
        try:
            k = int(self.thread_entry.get())
            if k <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Enter a valid positive integer for threads")
            return

        # Enable buttons (actual pool creation will replace this)
        self.pool_created = True
        self.status_pool.config(text=f"Pool Status: Running")
        self.status_workers.config(text=f"Workers: {k}")
        self.add_btn.config(state="normal")
        self.shutdown_btn.config(state="normal")
        self.log_message(f"Pool created with {k} workers (skeleton)")

    def add_task(self):
        if not self.pool_created:
            messagebox.showwarning("Warning", "Create pool first")
            return
        self.task_id_counter += 1
        tid = self.task_id_counter
        # Add visual rectangle for queued task
        x = 10 + len(self.visual_items) * 60
        rect = self.canvas.create_rectangle(x, 10, x+50, 60, fill="#ffd966")
        txt = self.canvas.create_text(x+25, 35, text=str(tid))
        self.visual_items.append((rect, txt))
        self.status_queued.config(text=f"Queued: {len(self.visual_items)}")
        self.log_message(f"Task {tid} queued (skeleton)")
        # NOTE: worker execution logic to remove rectangles will be implemented later

    def shutdown_pool(self):
        if not self.pool_created:
            return
        self.pool_created = False
        self.status_pool.config(text="Pool Status: Not created")
        self.status_workers.config(text="Workers: 0")
        self.add_btn.config(state="disabled")
        self.shutdown_btn.config(state="disabled")
        self.canvas.delete("all")
        self.visual_items.clear()
        self.status_queued.config(text="Queued: 0")
        self.log_message("Pool shutdown (skeleton)")

    def log_message(self, s):
        self.log.config(state="normal")
        self.log.insert("end", s + "\n")
        self.log.see("end")
        self.log.config(state="disabled")

if __name__ == "__main__":
    root = tk.Tk()
    app = V3Skeleton(root)
    root.mainloop()

"""
v4_threadpool_gui.py
Version 4: Tkinter GUI + ThreadPool + realtime timestamped log + queue visualization.

Run:
    python v4_threadpool_gui.py

Features:
- Enter thread count and Create Pool
- Add Task button (tasks simulate work and post logs)
- Shutdown button (graceful)
- Scrollable log showing timestamped messages from workers
- Visual queue: queued task boxes appear, removed when taken by worker
- Safe GUI updates using gui_queue polled by main thread
"""

import threading
from queue import Queue, Empty
import time
import tkinter as tk
from tkinter import scrolledtext, messagebox
from datetime import datetime
import random

# ------------------------------
# ThreadPool implementation
# ------------------------------
class ThreadPool:
    def __init__(self):
        # tasks queue (callables)
        self.tasks = Queue()
        self.workers = []
        self.stop_event = threading.Event()
        self.lock = threading.Lock()
        self.next_task_id = 1  # local counter if needed

    def create(self, n, gui_queue=None):
        """Create n worker threads. If a pool already exists, does nothing."""
        if self.workers:
            return
        self.stop_event.clear()
        for i in range(n):
            t = threading.Thread(target=self._worker_loop, args=(i, gui_queue), daemon=True)
            t.start()
            self.workers.append(t)

    def _worker_loop(self, worker_index, gui_queue):
        """Worker thread: waits for tasks and executes them."""
        while not self.stop_event.is_set():
            try:
                task_info = self.tasks.get(timeout=0.2)  # blocks briefly for new tasks
            except Empty:
                continue
            if task_info is None:
                # shutdown sentinel
                self.tasks.task_done()
                break
            task_id, task_callable = task_info
            # Notify GUI: task started
            if gui_queue:
                gui_queue.put(("log", timestamp(), f"Task {task_id} started on worker {worker_index}"))
                gui_queue.put(("task_started", task_id))
            try:
                task_callable()  # run task
            except Exception as e:
                if gui_queue:
                    gui_queue.put(("log", timestamp(), f"Task {task_id} raised exception: {e}"))
            # Notify GUI: task finished
            if gui_queue:
                gui_queue.put(("log", timestamp(), f"Task {task_id} finished on worker {worker_index}"))
                gui_queue.put(("task_finished", task_id))
            self.tasks.task_done()

    def submit(self, task_callable):
        """Submit a callable as a task. Returns an assigned task id."""
        with self.lock:
            tid = self.next_task_id
            self.next_task_id += 1
        self.tasks.put((tid, task_callable))
        return tid

    def shutdown(self):
        """Graceful shutdown: signal threads to stop and join them."""
        self.stop_event.set()
        # push sentinel None for each worker to ensure they exit quickly
        for _ in self.workers:
            self.tasks.put(None)
        for t in self.workers:
            t.join()
        self.workers = []


# ------------------------------
# Helper functions
# ------------------------------
def timestamp():
    """Return current time string for logs."""
    return datetime.now().strftime("%H:%M:%S")

# Sample task factory: simulates work for a given duration
def make_sample_task(duration_ms=700):
    def task():
        # simulate CPU or IO work
        time.sleep(duration_ms / 1000.0)
    return task

# ------------------------------
# GUI Application
# ------------------------------
class ThreadPoolGUI:
    def __init__(self, root):
        self.root = root
        root.title("ThreadPool Visualizer - Version 4")
        root.geometry("900x600")
        self.gui_queue = Queue()  # thread-safe queue for GUI updates from workers

        # ThreadPool object (created on Create Pool)
        self.pool = ThreadPool()

        # Visual state tracking
        self.queued_visuals = {}   # task_id -> (rect_id, text_id)
        self.visual_order = []     # ordered list of task_ids for queue display
        self.max_visual_slots = 12 # for horizontal display
        self.task_count = 0

        # Left control panel
        self.left = tk.Frame(root, width=300, bg="#f5f5f5")
        self.left.pack(side="left", fill="y", padx=8, pady=8)

        tk.Label(self.left, text="ThreadPool Controller", font=("Helvetica", 14, "bold"), bg="#f5f5f5").pack(pady=(6,12))

        tk.Label(self.left, text="Threads:", bg="#f5f5f5").pack(anchor="w", padx=12)
        self.thread_entry = tk.Entry(self.left, width=10)
        self.thread_entry.insert(0, "4")
        self.thread_entry.pack(padx=12, pady=6)

        self.create_btn = tk.Button(self.left, text="Create Pool", bg="#2ecc71", fg="white", width=20, command=self.create_pool)
        self.create_btn.pack(padx=12, pady=6)

        self.add_btn = tk.Button(self.left, text="Add Task", bg="#3498db", fg="white", width=20, command=self.add_task, state="disabled")
        self.add_btn.pack(padx=12, pady=6)

        self.shutdown_btn = tk.Button(self.left, text="Shutdown", bg="#e74c3c", fg="white", width=20, command=self.shutdown_pool, state="disabled")
        self.shutdown_btn.pack(padx=12, pady=6)

        # task duration slider
        tk.Label(self.left, text="Task duration (ms):", bg="#f5f5f5").pack(anchor="w", padx=12, pady=(12,0))
        self.duration_scale = tk.Scale(self.left, from_=100, to=3000, orient="horizontal", length=200, bg="#f5f5f5")
        self.duration_scale.set(700)
        self.duration_scale.pack(padx=12, pady=(0,12))

        # status labels
        self.status_pool = tk.Label(self.left, text="Pool Status: Not created", bg="#f5f5f5")
        self.status_pool.pack(padx=12, pady=(8,4))
        self.status_workers = tk.Label(self.left, text="Workers: 0", bg="#f5f5f5")
        self.status_workers.pack(padx=12, pady=2)
        self.status_queued = tk.Label(self.left, text="Queued: 0", bg="#f5f5f5")
        self.status_queued.pack(padx=12, pady=2)

        # Right panel for visuals and logs
        self.right = tk.Frame(root, bg="#ffffff")
        self.right.pack(side="right", expand=True, fill="both", padx=8, pady=8)

        # Queue visualization (canvas)
        tk.Label(self.right, text="Task Queue (visual):", font=("Helvetica",12), bg="#ffffff").pack(anchor="nw", padx=10, pady=(6,0))
        self.canvas = tk.Canvas(self.right, height=100, bg="#ffffff", highlightthickness=1, highlightbackground="#ddd")
        self.canvas.pack(fill="x", padx=10, pady=(4,8))

        # Worker indicator strip (small rectangles showing busy/idle)
        tk.Label(self.right, text="Workers:", font=("Helvetica",12), bg="#ffffff").pack(anchor="nw", padx=10)
        self.worker_frame = tk.Frame(self.right, bg="#ffffff")
        self.worker_frame.pack(anchor="nw", padx=10, pady=(4,8))
        self.worker_indicators = []  # list of (canvas, rect_id)

        # Scrollable log
        tk.Label(self.right, text="Live Log (timestamped):", font=("Helvetica",12), bg="#ffffff").pack(anchor="nw", padx=10)
        self.log = scrolledtext.ScrolledText(self.right, state="disabled", height=18)
        self.log.pack(fill="both", expand=True, padx=10, pady=(4,10))

        # start polling gui_queue
        self.root.after(150, self.process_gui_queue)

        # handle close
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    # ----------------------
    # GUI ↔ ThreadPool wiring
    # ----------------------
    def create_pool(self):
        if self.pool.workers:
            messagebox.showinfo("Info", "Pool already created")
            return
        try:
            k = int(self.thread_entry.get())
            if k <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Enter a valid positive integer for threads")
            return

        # create worker indicators
        self._setup_worker_indicators(k)

        # create pool and supply gui_queue for callbacks
        self.pool.create(k, gui_queue=self.gui_queue)

        self.create_btn.config(state="disabled")
        self.add_btn.config(state="normal")
        self.shutdown_btn.config(state="normal")
        self.status_pool.config(text="Pool Status: Running")
        self.status_workers.config(text=f"Workers: {k}")
        self.log_message(f"{timestamp()} - Pool created with {k} workers")

    def add_task(self):
        # create a task that will sleep for chosen ms and do nothing else
        dur = self.duration_scale.get()
        tid = self.pool.submit(make_sample_task(dur))
        self.task_count += 1
        # visual: add rectangle for queued task
        self._append_queue_visual(tid)
        self.status_queued.config(text=f"Queued: {len(self.visual_order)}")
        self.log_message(f"{timestamp()} - Task {tid} queued (duration {dur} ms)")

    def shutdown_pool(self):
        if not self.pool.workers:
            return
        self.pool.shutdown()
        self.log_message(f"{timestamp()} - Pool shutdown initiated")
        # reset UI state
        self.create_btn.config(state="normal")
        self.add_btn.config(state="disabled")
        self.shutdown_btn.config(state="disabled")
        self.status_pool.config(text="Pool Status: Not created")
        self.status_workers.config(text="Workers: 0")
        # clear worker indicators
        for w in self.worker_indicators:
            w[0].destroy()
        self.worker_indicators = []
        # clear queued visuals
        self.canvas.delete("all")
        self.queued_visuals.clear()
        self.visual_order.clear()
        self.status_queued.config(text="Queued: 0")

    # ----------------------
    # Visual helpers
    # ----------------------
    def _append_queue_visual(self, task_id):
        """Place a small rectangle with task id into the canvas, horizontally."""
        xbase = 10 + len(self.visual_order) * 70
        if len(self.visual_order) >= self.max_visual_slots:
            # shift left if overflow: remove oldest visual (but keep it logically queued)
            oldest = self.visual_order.pop(0)
            rect_id, txt_id = self.queued_visuals.pop(oldest)
            self.canvas.delete(rect_id)
            self.canvas.delete(txt_id)
            # shift existing visuals left by 70 px
            for tid in list(self.visual_order):
                rect_id, txt_id = self.queued_visuals[tid]
                self.canvas.move(rect_id, -70, 0)
                self.canvas.move(txt_id, -70, 0)
            xbase = 10 + (len(self.visual_order)) * 70

        rect = self.canvas.create_rectangle(xbase, 20, xbase + 60, 80, fill="#ffd966", outline="#c79b3a")
        txt = self.canvas.create_text(xbase + 30, 48, text=str(task_id), font=("Helvetica", 12, "bold"))
        self.queued_visuals[task_id] = (rect, txt)
        self.visual_order.append(task_id)

    def _remove_queue_visual(self, task_id):
        """Remove visual rectangle when the task starts executing."""
        if task_id in self.queued_visuals:
            rect_id, txt_id = self.queued_visuals.pop(task_id)
            try:
                self.canvas.delete(rect_id)
                self.canvas.delete(txt_id)
            except Exception:
                pass
            # also remove from visual_order
            if task_id in self.visual_order:
                self.visual_order.remove(task_id)
                # shift left remaining visuals
                for i, tid in enumerate(self.visual_order):
                    rect_id, txt_id = self.queued_visuals[tid]
                    target_x = 10 + i * 70
                    # find current bbox and move to target (simple approach)
                    self.canvas.coords(rect_id, target_x, 20, target_x + 60, 80)
                    self.canvas.coords(txt_id, target_x + 30, 48)

    def _setup_worker_indicators(self, k):
        """Create small canvas widgets to indicate worker busy/idle status."""
        # destroy previous
        for w in self.worker_indicators:
            w[0].destroy()
        self.worker_indicators.clear()
        for i in range(k):
            c = tk.Canvas(self.worker_frame, width=60, height=24, bg="#ffffff", highlightthickness=0)
            c.pack(side="left", padx=6)
            rect = c.create_rectangle(2, 2, 58, 22, fill="#bdc3c7", outline="#7f8c8d")
            text = c.create_text(30, 12, text=f"W{i}", fill="black", font=("Helvetica", 9, "bold"))
            self.worker_indicators.append((c, rect, text))

    def _set_worker_busy(self, worker_index, busy=True):
        if worker_index < len(self.worker_indicators):
            c, rect, text = self.worker_indicators[worker_index]
            color = "#e74c3c" if busy else "#2ecc71"
            try:
                c.itemconfig(rect, fill=color)
            except Exception:
                pass

    # ----------------------
    # GUI log / queue processing
    # ----------------------
    def log_message(self, s):
        """Append a line to the scrollable log (run in main thread)."""
        self.log.config(state="normal")
        self.log.insert("end", s + "\n")
        self.log.see("end")
        self.log.config(state="disabled")

    def process_gui_queue(self):
        """Process messages from workers and other threads."""
        try:
            while True:
                msg = self.gui_queue.get_nowait()
                if not isinstance(msg, tuple) or len(msg) < 2:
                    continue
                kind = msg[0]
                if kind == "log":
                    _, tstr, text = msg
                    self.log_message(f"{tstr} - {text}")
                elif kind == "task_started":
                    _, task_id = msg
                    # remove the visual box from queue (it moved to worker)
                    self._remove_queue_visual(task_id)
                    self.status_queued.config(text=f"Queued: {len(self.visual_order)}")
                elif kind == "task_finished":
                    _, task_id = msg
                    # nothing else here; logs already added
                    pass
                elif kind == "worker_busy":
                    _, idx, busy = msg
                    self._set_worker_busy(idx, busy)
                # mark processed
                self.gui_queue.task_done()
        except Empty:
            pass
        # schedule next poll
        self.root.after(120, self.process_gui_queue)

    def on_close(self):
        """Handle window close; ensure pool shutdown."""
        if self.pool.workers:
            if messagebox.askyesno("Confirm Exit", "Pool is running. Shutdown and exit?"):
                self.pool.shutdown()
            else:
                return
        self.root.destroy()


# ------------------------------
# Run application
# ------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = ThreadPoolGUI(root)
    root.mainloop()

"""
v5_threadpool_gui.py
Version 5: Adds simple task movement animation to the v4 ThreadPool GUI.

Run:
    python v5_threadpool_gui.py

Notes:
- This extends the v4 design: tasks are queued visually; when a worker starts a task,
  a small circle animates from the queue region to the worker indicator.
- GUI updates remain thread-safe via gui_queue.
- Keep this file single-file for easy commits and understanding.
"""

import threading
from queue import Queue, Empty
import time
import tkinter as tk
from tkinter import scrolledtext, messagebox
from datetime import datetime

# ------------------------------
# ThreadPool implementation (same core as v4)
# ------------------------------
class ThreadPool:
    def __init__(self):
        self.tasks = Queue()
        self.workers = []
        self.stop_event = threading.Event()
        self.lock = threading.Lock()
        self.next_task_id = 1

    def create(self, n, gui_queue=None):
        if self.workers:
            return
        self.stop_event.clear()
        for i in range(n):
            t = threading.Thread(target=self._worker_loop, args=(i, gui_queue), daemon=True)
            t.start()
            self.workers.append(t)

    def _worker_loop(self, worker_index, gui_queue):
        while not self.stop_event.is_set():
            try:
                task_info = self.tasks.get(timeout=0.2)
            except Empty:
                continue
            if task_info is None:
                self.tasks.task_done()
                break
            task_id, task_callable = task_info
            if gui_queue:
                gui_queue.put(("log", timestamp(), f"Task {task_id} started on worker {worker_index}"))
                gui_queue.put(("task_started", task_id, worker_index))
            try:
                task_callable()
            except Exception as e:
                if gui_queue:
                    gui_queue.put(("log", timestamp(), f"Task {task_id} raised exception: {e}"))
            if gui_queue:
                gui_queue.put(("log", timestamp(), f"Task {task_id} finished on worker {worker_index}"))
                gui_queue.put(("task_finished", task_id, worker_index))
            self.tasks.task_done()

    def submit(self, task_callable):
        with self.lock:
            tid = self.next_task_id
            self.next_task_id += 1
        self.tasks.put((tid, task_callable))
        return tid

    def shutdown(self):
        self.stop_event.set()
        for _ in self.workers:
            self.tasks.put(None)
        for t in self.workers:
            t.join()
        self.workers = []

# ------------------------------
# Helpers
# ------------------------------
def timestamp():
    return datetime.now().strftime("%H:%M:%S")

def make_sample_task(duration_ms=700):
    def task():
        time.sleep(duration_ms / 1000.0)
    return task

# ------------------------------
# GUI Application with animation
# ------------------------------
class ThreadPoolGUIv5:
    def __init__(self, root):
        self.root = root
        root.title("ThreadPool Visualizer - Version 5 (Animation)")
        root.geometry("980x620")
        self.gui_queue = Queue()

        # ThreadPool
        self.pool = ThreadPool()

        # Visual state
        self.queued_visuals = {}     # task_id -> (rect_id, text_id)  (rect here used for label background)
        self.visual_order = []       # ordered list of task_ids
        self.task_count = 0
        self.max_visual_slots = 12

        # Animation state
        self.animations = []         # list of dicts: { 'id': canvas_id, 'x','y','tx','ty','steps','step' }
        self.anim_tick_ms = 40       # animation update every 40ms (~25fps)

        # Layout
        self._build_layout()

        # Start polling queues
        self.root.after(120, self.process_gui_queue)
        self.root.after(self.anim_tick_ms, self.step_animations)

        # close
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def _build_layout(self):
        # Left control panel
        self.left = tk.Frame(self.root, width=320, bg="#f5f5f5")
        self.left.pack(side="left", fill="y", padx=8, pady=8)

        tk.Label(self.left, text="ThreadPool Controller", font=("Helvetica", 14, "bold"), bg="#f5f5f5").pack(pady=(6,12))
        tk.Label(self.left, text="Threads:", bg="#f5f5f5").pack(anchor="w", padx=12)
        self.thread_entry = tk.Entry(self.left, width=10)
        self.thread_entry.insert(0, "4")
        self.thread_entry.pack(padx=12, pady=6)

        self.create_btn = tk.Button(self.left, text="Create Pool", bg="#27ae60", fg="white", width=20, command=self.create_pool)
        self.create_btn.pack(padx=12, pady=6)
        self.add_btn = tk.Button(self.left, text="Add Task", bg="#2980b9", fg="white", width=20, command=self.add_task, state="disabled")
        self.add_btn.pack(padx=12, pady=6)
        self.shutdown_btn = tk.Button(self.left, text="Shutdown", bg="#c0392b", fg="white", width=20, command=self.shutdown_pool, state="disabled")
        self.shutdown_btn.pack(padx=12, pady=6)

        tk.Label(self.left, text="Task duration (ms):", bg="#f5f5f5").pack(anchor="w", padx=12, pady=(12,0))
        self.duration_scale = tk.Scale(self.left, from_=100, to=3000, orient="horizontal", length=240, bg="#f5f5f5")
        self.duration_scale.set(700)
        self.duration_scale.pack(padx=12, pady=(0,12))

        self.status_pool = tk.Label(self.left, text="Pool Status: Not created", bg="#f5f5f5")
        self.status_pool.pack(padx=12, pady=(8,4))
        self.status_workers = tk.Label(self.left, text="Workers: 0", bg="#f5f5f5")
        self.status_workers.pack(padx=12, pady=2)
        self.status_queued = tk.Label(self.left, text="Queued: 0", bg="#f5f5f5")
        self.status_queued.pack(padx=12, pady=2)

        # Right panel
        self.right = tk.Frame(self.root, bg="#ffffff")
        self.right.pack(side="right", expand=True, fill="both", padx=8, pady=8)

        tk.Label(self.right, text="Task Queue (visual):", font=("Helvetica",12), bg="#ffffff").pack(anchor="nw", padx=10, pady=(6,0))
        self.canvas = tk.Canvas(self.right, height=120, bg="#ffffff", highlightthickness=1, highlightbackground="#ddd")
        self.canvas.pack(fill="x", padx=10, pady=(4,8))

        tk.Label(self.right, text="Workers:", font=("Helvetica",12), bg="#ffffff").pack(anchor="nw", padx=10)
        self.worker_frame = tk.Frame(self.right, bg="#ffffff")
        self.worker_frame.pack(anchor="nw", padx=10, pady=(4,8))
        self.worker_indicators = []

        tk.Label(self.right, text="Live Log (timestamped):", font=("Helvetica",12), bg="#ffffff").pack(anchor="nw", padx=10)
        self.log = scrolledtext.ScrolledText(self.right, state="disabled", height=18)
        self.log.pack(fill="both", expand=True, padx=10, pady=(4,10))

    # -------------------
    # Core wiring
    # -------------------
    def create_pool(self):
        if self.pool.workers:
            messagebox.showinfo("Info", "Pool already created")
            return
        try:
            k = int(self.thread_entry.get())
            if k <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Enter a valid positive integer for threads")
            return

        self._setup_worker_indicators(k)
        self.pool.create(k, gui_queue=self.gui_queue)
        self.create_btn.config(state="disabled")
        self.add_btn.config(state="normal")
        self.shutdown_btn.config(state="normal")
        self.status_pool.config(text="Pool Status: Running")
        self.status_workers.config(text=f"Workers: {k}")
        self.log_message(f"{timestamp()} - Pool created with {k} workers")

    def add_task(self):
        dur = self.duration_scale.get()
        tid = self.pool.submit(make_sample_task(dur))
        self.task_count += 1
        self._append_queue_visual(tid)
        self.status_queued.config(text=f"Queued: {len(self.visual_order)}")
        self.log_message(f"{timestamp()} - Task {tid} queued (duration {dur} ms)")

    def shutdown_pool(self):
        if not self.pool.workers:
            return
        self.pool.shutdown()
        self.log_message(f"{timestamp()} - Pool shutdown initiated")
        self.create_btn.config(state="normal")
        self.add_btn.config(state="disabled")
        self.shutdown_btn.config(state="disabled")
        self.status_pool.config(text="Pool Status: Not created")
        self.status_workers.config(text="Workers: 0")
        for w in self.worker_indicators:
            w[0].destroy()
        self.worker_indicators = []
        # clear canvas visuals and animations
        self.canvas.delete("all")
        self.queued_visuals.clear()
        self.visual_order.clear()
        self.status_queued.config(text="Queued: 0")
        self.animations.clear()

    # -------------------
    # Visual helpers (queue and worker indicators)
    # -------------------
    def _append_queue_visual(self, task_id):
        xbase = 10 + len(self.visual_order) * 72
        if len(self.visual_order) >= self.max_visual_slots:
            oldest = self.visual_order.pop(0)
            rect_id, txt_id = self.queued_visuals.pop(oldest)
            try:
                self.canvas.delete(rect_id)
                self.canvas.delete(txt_id)
            except Exception:
                pass
            for i, tid in enumerate(self.visual_order):
                rect_id, txt_id = self.queued_visuals[tid]
                target_x = 10 + i * 72
                self.canvas.coords(rect_id, target_x, 20, target_x + 62, 100)
                self.canvas.coords(txt_id, target_x + 31, 60)
            xbase = 10 + len(self.visual_order) * 72

        rect = self.canvas.create_rectangle(xbase, 20, xbase + 62, 100, fill="#ffd966", outline="#c79b3a")
        txt = self.canvas.create_text(xbase + 31, 60, text=str(task_id), font=("Helvetica", 12, "bold"))
        self.queued_visuals[task_id] = (rect, txt)
        self.visual_order.append(task_id)

    def _remove_queue_visual(self, task_id):
        if task_id in self.queued_visuals:
            rect_id, txt_id = self.queued_visuals.pop(task_id)
            try:
                self.canvas.delete(rect_id)
                self.canvas.delete(txt_id)
            except Exception:
                pass
            if task_id in self.visual_order:
                self.visual_order.remove(task_id)
                for i, tid in enumerate(self.visual_order):
                    rect_id, txt_id = self.queued_visuals[tid]
                    target_x = 10 + i * 72
                    self.canvas.coords(rect_id, target_x, 20, target_x + 62, 100)
                    self.canvas.coords(txt_id, target_x + 31, 60)

    def _setup_worker_indicators(self, k):
        for w in self.worker_indicators:
            w[0].destroy()
        self.worker_indicators.clear()
        for i in range(k):
            c = tk.Canvas(self.worker_frame, width=70, height=28, bg="#ffffff", highlightthickness=0)
            c.pack(side="left", padx=6)
            rect = c.create_rectangle(2, 2, 68, 26, fill="#95a5a6", outline="#7f8c8d")
            text = c.create_text(35, 14, text=f"W{i}", fill="black", font=("Helvetica", 9, "bold"))
            self.worker_indicators.append((c, rect, text))

    def _set_worker_busy(self, worker_index, busy=True):
        if worker_index < len(self.worker_indicators):
            c, rect, text = self.worker_indicators[worker_index]
            color = "#e74c3c" if busy else "#2ecc71"
            try:
                c.itemconfig(rect, fill=color)
            except Exception:
                pass

    # -------------------
    # Animation logic
    # -------------------
    def launch_animation_to_worker(self, task_id, worker_index):
        """Create a simple circle at the approximate queue location and animate to worker indicator center."""
        # find initial position (if the task rectangle still exists, use its coords; else spawn at left)
        if task_id in self.queued_visuals:
            rect_id, txt_id = self.queued_visuals[task_id]
            coords = self.canvas.coords(rect_id)  # x1,y1,x2,y2
            start_x = (coords[0] + coords[2]) / 2
            start_y = (coords[1] + coords[3]) / 2
        else:
            start_x, start_y = 10, 60

        # target: center of worker indicator in screen coords -> map to canvas coordinates
        # get worker widget position relative to canvas: use winfo_root and canvas.winfo_root to compute offsets
        try:
            w_canvas_root_x = self.canvas.winfo_rootx()
            w_canvas_root_y = self.canvas.winfo_rooty()
            worker_canvas, _, _ = self.worker_indicators[worker_index]
            wx = worker_canvas.winfo_rootx()
            wy = worker_canvas.winfo_rooty()
            # compute target relative to canvas
            tx = (wx - w_canvas_root_x) + 35  # 35 ~ center of worker canvas
            ty = (wy - w_canvas_root_y) + 14
        except Exception:
            # fallback: animate to a default near-right spot
            tx = 700
            ty = 60

        # create circle on canvas
        cid = self.canvas.create_oval(start_x-8, start_y-8, start_x+8, start_y+8, fill="#3498db", outline="#21618c")
        anim = {
            'cid': cid,
            'x': start_x,
            'y': start_y,
            'tx': tx,
            'ty': ty,
            'steps': max(6, int(500 / self.anim_tick_ms)),  # ~500ms movement
            'step': 0,
            'task_id': task_id,
            'worker_index': worker_index
        }
        self.animations.append(anim)

    def step_animations(self):
        # advance each animation one step
        new_anims = []
        for a in self.animations:
            a['step'] += 1
            t = a['step'] / a['steps']
            if t > 1.0: t = 1.0
            nx = a['x'] + (a['tx'] - a['x']) * t
            ny = a['y'] + (a['ty'] - a['y']) * t
            # update canvas oval center
            try:
                self.canvas.coords(a['cid'], nx-8, ny-8, nx+8, ny+8)
            except Exception:
                continue
            if a['step'] >= a['steps']:
                # animation finished: remove circle and pulse worker
                try:
                    self.canvas.delete(a['cid'])
                except Exception:
                    pass
                # pulse worker indicator (brief busy flash) via gui_queue to reuse existing mechanism
                self.gui_queue.put(("worker_busy", a['worker_index'], True))
                # schedule clearing busy after short pause
                self.root.after(350, lambda idx=a['worker_index']: self.gui_queue.put(("worker_busy", idx, False)))
            else:
                new_anims.append(a)
        self.animations = new_anims
        # schedule next tick
        self.root.after(self.anim_tick_ms, self.step_animations)

    # -------------------
    # Process gui_queue: same as v4 but with animation trigger on task_started
    # -------------------
    def process_gui_queue(self):
        try:
            while True:
                msg = self.gui_queue.get_nowait()
                if not isinstance(msg, tuple) or len(msg) < 2:
                    continue
                kind = msg[0]
                if kind == "log":
                    _, tstr, text = msg
                    self.log_message(f"{tstr} - {text}")
                elif kind == "task_started":
                    # msg: ("task_started", task_id, worker_index)
                    _, task_id, worker_index = msg
                    # remove queued visual
                    self._remove_queue_visual(task_id)
                    self.status_queued.config(text=f"Queued: {len(self.visual_order)}")
                    # launch simple animation from last-known queue spot to worker
                    self.launch_animation_to_worker(task_id, worker_index)
                elif kind == "task_finished":
                    # currently just log exists already
                    pass
                elif kind == "worker_busy":
                    _, idx, busy = msg
                    self._set_worker_busy(idx, busy)
                self.gui_queue.task_done()
        except Empty:
            pass
        self.root.after(120, self.process_gui_queue)

    def log_message(self, s):
        self.log.config(state="normal")
        self.log.insert("end", s + "\n")
        self.log.see("end")
        self.log.config(state="disabled")

    def on_close(self):
        if self.pool.workers:
            if messagebox.askyesno("Confirm Exit", "Pool is running. Shutdown and exit?"):
                self.pool.shutdown()
            else:
                return
        self.root.destroy()

# ------------------------------
# Run
# ------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = ThreadPoolGUIv5(root)
    root.mainloop()

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time

class SchedulerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("CPU Scheduler - Version 6")
        self.root.geometry("700x500")

        self.processes = []
        self.build_ui()

    def build_ui(self):
        title = tk.Label(self.root, text="CPU Scheduler (Version 6)", font=("Arial", 18))
        title.pack(pady=10)

        # Algorithm chooser
        algo_frame = tk.Frame(self.root)
        algo_frame.pack()

        tk.Label(algo_frame, text="Select Algorithm:", font=("Arial", 12)).grid(row=0, column=0)
        self.algo_choice = ttk.Combobox(
            algo_frame,
            values=["FCFS", "SJF", "Priority", "Round Robin"],
            state="readonly",
            width=20
        )
        self.algo_choice.grid(row=0, column=1)
        self.algo_choice.current(0)

        # Process input frame
        input_frame = tk.Frame(self.root)
        input_frame.pack(pady=10)

        tk.Label(input_frame, text="Process ID").grid(row=0, column=0)
        tk.Label(input_frame, text="Burst Time").grid(row=0, column=1)
        tk.Label(input_frame, text="Priority").grid(row=0, column=2)

        self.pid = tk.Entry(input_frame, width=10)
        self.burst = tk.Entry(input_frame, width=10)
        self.priority = tk.Entry(input_frame, width=10)

        self.pid.grid(row=1, column=0)
        self.burst.grid(row=1, column=1)
        self.priority.grid(row=1, column=2)

        add_btn = tk.Button(self.root, text="Add Process", command=self.add_process)
        add_btn.pack()

        self.output_box = tk.Text(self.root, height=12, width=80)
        self.output_box.pack(pady=10)

        start_btn = tk.Button(self.root, text="Start Scheduling", command=self.start_scheduling)
        start_btn.pack()

    def add_process(self):
        try:
            p = self.pid.get()
            b = int(self.burst.get())
            pr = int(self.priority.get() or 0)
            self.processes.append([p, b, pr])
            self.output_box.insert(tk.END, f"Added: {p} (BT={b}, PR={pr})\n")
        except ValueError:
            messagebox.showerror("Error", "Invalid input")

    def start_scheduling(self):
        if not self.processes:
            messagebox.showerror("Error", "Add processes first")
            return

        t = threading.Thread(target=self.run_scheduler)
        t.start()

    def log(self, msg):
        self.output_box.insert(tk.END, msg + "\n")
        self.output_box.see(tk.END)
        time.sleep(0.5)

    # Scheduler core
    def run_scheduler(self):
        algo = self.algo_choice.get()
        procs = [p[:] for p in self.processes]

        self.log(f"Running {algo} scheduling...")

        if algo == "FCFS":
            for p in procs:
                self.log(f"Running {p[0]} for {p[1]} ms")
        elif algo == "SJF":
            procs.sort(key=lambda x: x[1])
            for p in procs:
                self.log(f"SJF picked {p[0]} (BT={p[1]})")
        elif algo == "Priority":
            procs.sort(key=lambda x: x[2])
            for p in procs:
                self.log(f"Priority picked {p[0]} (PR={p[2]})")
        elif algo == "Round Robin":
            quantum = 4
            self.log(f"Quantum = {quantum}")
            q = procs[:]
            while q:
                p = q.pop(0)
                run = min(quantum, p[1])
                self.log(f"RR running {p[0]} for {run} ms")
                p[1] -= run
                if p[1] > 0:
                    q.append(p)

        self.log("Scheduling Complete.")

root = tk.Tk()
app = SchedulerGUI(root)
root.mainloop()

import tkinter as tk
from tkinter import ttk
import threading
import time
import queue

class MultiLevelCPU:
    def __init__(self):
        self.queues = {
            "High": queue.Queue(),
            "Medium": queue.Queue(),
            "Low": queue.Queue()
        }
        self.running = False
        self.timeline_log = []

    def add_task(self, name, burst, priority):
        self.queues[priority].put([name, burst])

    def get_next_task(self):
        for level in ["High", "Medium", "Low"]:
            if not self.queues[level].empty():
                return level, self.queues[level].get()
        return None, None

    def run(self, update_ui_callback):
        self.running = True
        while self.running:
            level, task = self.get_next_task()
            if task is None:
                time.sleep(0.2)
                continue

            name, burst = task
            for t in range(burst):
                if not self.running:
                    return
                update_ui_callback(name, level, t + 1, burst)
                time.sleep(0.25)

            self.timeline_log.append(f"{name} finished from {level} queue")

    def stop(self):
        self.running = False


class CPU_GUI:
    def __init__(self, root):
        self.cpu = MultiLevelCPU()
        self.root = root
        root.title("Version 7: Multi-Level CPU Scheduler")
        root.geometry("700x500")

        self.setup_ui()

    def setup_ui(self):
        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        tk.Label(frame, text="Task Name").grid(row=0, column=0)
        tk.Label(frame, text="Burst Time").grid(row=0, column=1)
        tk.Label(frame, text="Priority").grid(row=0, column=2)

        self.name_entry = tk.Entry(frame)
        self.burst_entry = tk.Entry(frame)

        self.name_entry.grid(row=1, column=0)
        self.burst_entry.grid(row=1, column=1)

        self.priority = ttk.Combobox(frame, values=["High", "Medium", "Low"], width=10)
        self.priority.grid(row=1, column=2)
        self.priority.current(0)

        tk.Button(frame, text="Add Task", command=self.add_task).grid(row=1, column=3, padx=10)

        self.start_btn = tk.Button(self.root, text="Start CPU", command=self.start_cpu)
        self.start_btn.pack(pady=10)

        self.progress = ttk.Progressbar(self.root, length=500)
        self.progress.pack(pady=10)

        self.status = tk.Label(self.root, text="Waiting...", font=("Arial", 12))
        self.status.pack()

        self.timeline = tk.Listbox(self.root, height=10, width=80)
        self.timeline.pack(pady=10)

    def add_task(self):
        name = self.name_entry.get()
        burst = int(self.burst_entry.get())
        pr = self.priority.get()

        self.cpu.add_task(name, burst, pr)
        self.timeline.insert(tk.END, f"Added {name} [{burst}] to {pr}")

    def update_ui(self, name, level, current, total):
        self.status.config(text=f"Running {name} from {level} ({current}/{total})")
        self.progress["value"] = (current / total) * 100

    def start_cpu(self):
        self.start_btn.config(state="disabled")
        th = threading.Thread(target=self.cpu.run, args=(self.update_ui,))
        th.daemon = True
        th.start()


root = tk.Tk()
app = CPU_GUI(root)
root.mainloop()

"""
v8_timeline.py
Version 8: Simple Thread Timeline Visualization

Run:
    python v8_timeline.py
"""
import threading
from queue import Queue, Empty
import time
import tkinter as tk
from tkinter import scrolledtext, messagebox
from datetime import datetime
import random

# -----------------------------
# ThreadPool (workers only send GUI messages)
# -----------------------------
class ThreadPool:
    def __init__(self):
        self.tasks = Queue()
        self.workers = []           # list of (Thread, index)
        self.stop_event = threading.Event()
        self.lock = threading.Lock()
        self.next_task_id = 1

    def create(self, n, gui_queue=None):
        if self.workers:
            return
        self.stop_event.clear()
        for i in range(n):
            t = threading.Thread(target=self._worker_loop, args=(i, gui_queue), daemon=True)
            t.start()
            self.workers.append((t, i))

    def add_worker(self, gui_queue=None):
        idx = len(self.workers)
        t = threading.Thread(target=self._worker_loop, args=(idx, gui_queue), daemon=True)
        t.start()
        self.workers.append((t, idx))
        return idx

    def remove_worker(self):
        if not self.workers:
            return False
        # signal: put None so one worker exits
        self.tasks.put(None)
        return True

    def submit(self, task_callable):
        with self.lock:
            tid = self.next_task_id
            self.next_task_id += 1
        self.tasks.put((tid, task_callable))
        return tid

    def _worker_loop(self, worker_index, gui_queue):
        while not self.stop_event.is_set():
            try:
                item = self.tasks.get(timeout=0.2)
            except Empty:
                continue
            if item is None:
                self.tasks.task_done()
                break
            task_id, task_callable = item
            # signal GUI that task started (include estimated duration if available)
            if gui_queue:
                # Worker doesn't know duration, but we send a "start" before execution.
                gui_queue.put(("task_started", task_id, worker_index, timestamp()))
            try:
                task_callable()
            except Exception as e:
                if gui_queue:
                    gui_queue.put(("log", timestamp(), f"Task {task_id} error: {e}"))
            # signal GUI that task finished
            if gui_queue:
                gui_queue.put(("task_finished", task_id, worker_index, timestamp()))
            self.tasks.task_done()

    def shutdown(self):
        self.stop_event.set()
        # send sentinel for each worker to exit quickly
        for _ in self.workers:
            self.tasks.put(None)
        for t, _ in self.workers:
            t.join()
        self.workers.clear()

# -----------------------------
# Helpers
# -----------------------------
def timestamp():
    return datetime.now().strftime("%H:%M:%S")

def make_sleep_task(duration_ms):
    """Return a callable that sleeps for duration_ms milliseconds."""
    def task():
        time.sleep(duration_ms / 1000.0)
    return task

def color_for_index(i):
    palette = ["#3498db","#2ecc71","#f1c40f","#9b59b6","#e67e22","#1abc9c","#e74c3c"]
    return palette[i % len(palette)]

# -----------------------------
# GUI: includes timeline visualization
# -----------------------------
class TimelineGUI:
    def __init__(self, root):
        self.root = root
        root.title("Thread Timeline Visualizer - v8")
        root.geometry("980x620")
        self.gui_queue = Queue()
        self.pool = ThreadPool()

        # visual bookkeeping
        self.timeline_lane_height = 28
        self.timeline_margin = 6
        self.lanes = []               # one lane per worker: dicts with start_x (next x), canvas ids
        self.active_bars = {}         # task_id -> bar info {'rect', 'lane', 'start_x', 'target_width'}
        self.bar_speed_px_per_tick = 5   # growth speed (visual); not tied to real time exactly
        self.anim_tick_ms = 80

        # queued visuals (small boxes)
        self.queued_visuals = {}
        self.visual_order = []

        # Build UI
        self._build_ui()

        # Poll GUI queue
        self.root.after(120, self._process_gui_queue)
        self.root.after(self.anim_tick_ms, self._step_bars)

        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

    def _build_ui(self):
        # Left controls
        left = tk.Frame(self.root, width=300, bg="#f6f7f9")
        left.pack(side="left", fill="y", padx=8, pady=8)

        tk.Label(left, text="Thread Timeline Controller", font=("Arial", 14, "bold"), bg="#f6f7f9").pack(pady=(6,12))

        tk.Label(left, text="Initial workers:", bg="#f6f7f9").pack(anchor="w", padx=8)
        self.init_workers_entry = tk.Entry(left, width=8)
        self.init_workers_entry.insert(0, "4")
        self.init_workers_entry.pack(padx=8, pady=(0,8))

        self.create_btn = tk.Button(left, text="Create Pool", bg="#28a745", fg="white", width=18, command=self._create_pool)
        self.create_btn.pack(padx=8, pady=4)

        dynf = tk.Frame(left, bg="#f6f7f9")
        dynf.pack(pady=6)
        tk.Button(dynf, text="Add Worker", width=10, command=self._add_worker).pack(side="left", padx=6)
        tk.Button(dynf, text="Remove Worker", width=12, command=self._remove_worker).pack(side="left", padx=6)

        tk.Label(left, text="Task duration (ms):", bg="#f6f7f9").pack(anchor="w", padx=8, pady=(8,0))
        self.dur_scale = tk.Scale(left, from_=100, to=3000, orient="horizontal", length=220, bg="#f6f7f9")
        self.dur_scale.set(700)
        self.dur_scale.pack(padx=8, pady=(0,8))

        tk.Button(left, text="Add Task", bg="#007bff", fg="white", width=18, command=self._add_task).pack(padx=8, pady=6)

        self.lbl_pool = tk.Label(left, text="Pool: Not created", bg="#f6f7f9")
        self.lbl_pool.pack(padx=8, pady=(12,2))
        self.lbl_workers = tk.Label(left, text="Workers: 0", bg="#f6f7f9")
        self.lbl_workers.pack(padx=8, pady=2)
        self.lbl_queued = tk.Label(left, text="Queued: 0", bg="#f6f7f9")
        self.lbl_queued.pack(padx=8, pady=2)

        # Right: timeline canvas + log
        right = tk.Frame(self.root, bg="#ffffff")
        right.pack(side="right", expand=True, fill="both", padx=8, pady=8)

        tk.Label(right, text="Timeline (per-thread lanes):", bg="#ffffff", font=("Arial", 12)).pack(anchor="nw")
        self.timeline_canvas = tk.Canvas(right, height=250, bg="#ffffff", highlightthickness=1, highlightbackground="#ddd")
        self.timeline_canvas.pack(fill="x", padx=6, pady=(6,8))

        tk.Label(right, text="Queued Tasks (visual):", bg="#ffffff", font=("Arial", 12)).pack(anchor="nw")
        self.queue_canvas = tk.Canvas(right, height=80, bg="#fbfbfb", highlightthickness=1, highlightbackground="#eee")
        self.queue_canvas.pack(fill="x", padx=6, pady=(6,8))

        tk.Label(right, text="Live Log:", bg="#ffffff", font=("Arial", 12)).pack(anchor="nw")
        self.log = scrolledtext.ScrolledText(right, state="disabled", height=12)
        self.log.pack(fill="both", expand=True, padx=6, pady=(6,0))

    # ---------------------
    # Pool / UI handlers
    # ---------------------
    def _create_pool(self):
        if self.pool.workers:
            messagebox.showinfo("Info", "Pool already created")
            return
        try:
            k = int(self.init_workers_entry.get())
            assert k > 0
        except Exception:
            messagebox.showerror("Error", "Enter positive integer for workers")
            return
        self.pool.create(k, gui_queue=self.gui_queue)
        self._setup_lanes(k)
        self.create_btn.config(state="disabled")
        self.lbl_pool.config(text="Pool: Running")
        self.lbl_workers.config(text=f"Workers: {k}")
        self._log(f"{timestamp()} - Pool created ({k} workers)")

    def _add_worker(self):
        if not self.pool.workers:
            messagebox.showwarning("Warning", "Create pool first")
            return
        idx = self.pool.add_worker(gui_queue=self.gui_queue)
        self._setup_lanes(len(self.pool.workers))
        self.lbl_workers.config(text=f"Workers: {len(self.pool.workers)}")
        self._log(f"{timestamp()} - Worker {idx} added")

    def _remove_worker(self):
        if not self.pool.workers:
            messagebox.showwarning("Warning", "No workers to remove")
            return
        if self.pool.remove_worker():
            self._log(f"{timestamp()} - Removal signal sent to a worker")

    def _add_task(self):
        if not self.pool.workers:
            messagebox.showwarning("Warning", "Create pool first")
            return
        dur = self.dur_scale.get()
        tid = self.pool.submit(make_sleep_task(dur))
        self._append_queue_box(tid)
        self.lbl_queued.config(text=f"Queued: {len(self.visual_order)}")
        self._log(f"{timestamp()} - Task {tid} queued (duration {dur} ms)")

    def _shutdown(self):
        if self.pool.workers:
            self.pool.shutdown()
        self._log(f"{timestamp()} - Pool shutdown (manual)")

    # ---------------------
    # Timeline lanes & bars
    # ---------------------
    def _setup_lanes(self, count):
        # clear canvas and recompute lanes
        self.timeline_canvas.delete("all")
        self.lanes.clear()
        height = self.timeline_canvas.winfo_height() or 250
        lane_h = self.timeline_lane_height
        for i in range(count):
            y0 = self.timeline_margin + i * (lane_h + self.timeline_margin)
            y1 = y0 + lane_h
            # background rect for lane
            lane_bg = self.timeline_canvas.create_rectangle(0, y0, 1000, y1, fill="#f8f9fb", outline="")
            # lane label
            self.timeline_canvas.create_text(6, (y0+y1)/2, anchor="w", text=f"W{i}", font=("Arial", 9, "bold"))
            # next x start for new bars
            lane_info = {'index': i, 'next_x': 40, 'y0': y0, 'y1': y1}
            self.lanes.append(lane_info)

    def _start_bar_for_task(self, task_id, worker_index, duration_ms):
        """Create a new bar on the worker lane for the task and track it."""
        if worker_index >= len(self.lanes):
            return
        lane = self.lanes[worker_index]
        sx = lane['next_x']
        sy0 = lane['y0'] + 4
        sy1 = lane['y1'] - 4
        # initial tiny bar
        rect = self.timeline_canvas.create_rectangle(sx, sy0, sx+4, sy1, fill=color_for_index(worker_index), outline="")
        # store expected pixel target based on duration (simple scale: pixels per ms)
        pixels_per_ms = 0.06  # tweak for visible growth; simple mapping
        target_width = max(8, int(duration_ms * pixels_per_ms))
        self.active_bars[task_id] = {'rect': rect, 'lane': worker_index, 'current_w': 4, 'target_w': target_width, 'sx': sx}
        # reserve space for next bar (leave small gap)
        lane['next_x'] += target_width + 8

    def _grow_bars_tick(self):
        # increase each active bar by bar_speed_px_per_tick until target reached
        to_remove = []
        for tid, b in list(self.active_bars.items()):
            grow = self.bar_speed_px_per_tick
            if b['current_w'] >= b['target_w']:
                continue
            new_w = min(b['target_w'], b['current_w'] + grow)
            x1 = b['sx'] + new_w
            # update rectangle coords
            self.timeline_canvas.coords(b['rect'], b['sx'], self.lanes[b['lane']]['y0'] + 4, x1, self.lanes[b['lane']]['y1'] - 4)
            b['current_w'] = new_w
        # done (no removal here; finish when task_finished arrives)

    def _step_bars(self):
        # animate growth
        self._grow_bars_tick()
        self.root.after(self.anim_tick_ms, self._step_bars)

    # ---------------------
    # Queue visual (small boxes)
    # ---------------------
    def _append_queue_box(self, task_id):
        x = 8 + len(self.visual_order) * 54
        if len(self.visual_order) >= 10:
            # simple behavior: pop oldest visual
            old = self.visual_order.pop(0)
            if old in self.queued_visuals:
                r, t = self.queued_visuals.pop(old)
                try:
                    self.queue_canvas.delete(r); self.queue_canvas.delete(t)
                except Exception:
                    pass
            # shift left remaining
            for i, tid in enumerate(self.visual_order):
                r, t = self.queued_visuals[tid]
                tx = 8 + i * 54
                self.queue_canvas.coords(r, tx, 10, tx + 46, 70)
                self.queue_canvas.coords(t, tx + 23, 40)
            x = 8 + len(self.visual_order) * 54
        rect = self.queue_canvas.create_rectangle(x, 10, x + 46, 70, fill="#ffd966", outline="#c79b3a")
        txt = self.queue_canvas.create_text(x + 23, 40, text=str(task_id))
        self.queued_visuals[task_id] = (rect, txt)
        self.visual_order.append(task_id)

    def _remove_queue_box(self, task_id):
        if task_id in self.queued_visuals:
            r, t = self.queued_visuals.pop(task_id)
            try:
                self.queue_canvas.delete(r); self.queue_canvas.delete(t)
            except Exception:
                pass
            if task_id in self.visual_order:
                self.visual_order.remove(task_id)
                for i, tid in enumerate(self.visual_order):
                    r2, t2 = self.queued_visuals[tid]
                    nx = 8 + i * 54
                    self.queue_canvas.coords(r2, nx, 10, nx + 46, 70)
                    self.queue_canvas.coords(t2, nx + 23, 40)

    # ---------------------
    # GUI queue processing (messages from workers)
    # ---------------------
    def _process_gui_queue(self):
        try:
            while True:
                msg = self.gui_queue.get_nowait()
                if not isinstance(msg, tuple) or not msg:
                    continue
                kind = msg[0]
                if kind == "log":
                    _, tstr, text = msg
                    self._log(f"{tstr} - {text}")
                elif kind == "task_started":
                    _, task_id, widx, tstart = msg
                    # when worker picks the task, remove from queued visuals and create timeline bar
                    self._remove_queue_box(task_id)
                    self.lbl_queued.config(text=f"Queued: {len(self.visual_order)}")
                    # We don't know duration here; we can approximate by storing a mapping when submitting tasks.
                    # To keep it simple, embed duration into the log message earlier: we instead map task durations locally.
                    # For this implementation, we'll check expected duration map:
                    duration_ms = task_duration_map.pop(task_id, 700)
                    self._start_bar_for_task(task_id, widx, duration_ms)
                    self._log(f"{timestamp()} - Task {task_id} started on W{widx} (dur {duration_ms}ms)")
                elif kind == "task_finished":
                    _, task_id, widx, tend = msg
                    # when finished, we can mark bar as complete (set full width immediately)
                    if task_id in self.active_bars:
                        b = self.active_bars[task_id]
                        # set to final width instantly
                        final = b['sx'] + b['target_w']
                        self.timeline_canvas.coords(b['rect'], b['sx'], self.lanes[b['lane']]['y0'] + 4, final, self.lanes[b['lane']]['y1'] - 4)
                        # optionally remove from active_bars to stop further growth
                        del self.active_bars[task_id]
                    self._log(f"{timestamp()} - Task {task_id} finished on W{widx}")
                self.gui_queue.task_done()
        except Empty:
            pass
        self.root.after(120, self._process_gui_queue)

    # ---------------------
    # Logging helper
    # ---------------------
    def _log(self, s):
        self.log.config(state="normal")
        self.log.insert("end", s + "\n")
        self.log.see("end")
        self.log.config(state="disabled")

    def _on_close(self):
        if self.pool.workers:
            if messagebox.askyesno("Confirm", "Pool is running. Shutdown and exit?"):
                self.pool.shutdown()
            else:
                return
        self.root.destroy()

# -----------------------------
# Task duration map (keeps duration at submit time)
# -----------------------------
# This is a simple global map to remember the duration chosen at submission,
# so when the worker signals 'task_started' the GUI knows how wide the bar should be.
task_duration_map = {}

# -----------------------------
# Run application
# -----------------------------
if __name__ == "__main__":
    root = tk.Tk()
    gui = TimelineGUI(root)
    # monkey patch gui_queue into pool on create; submission will also register duration
    # override add task button to insert duration mapping before submit
    # We hook into _add_task already doing mapping inside _add_task.
    # But to ensure mapping is recorded, we will slightly adapt _add_task logic: (already handled)
    # For standalone clarity: replace pool.submit with wrapped function to set duration map.
    # We'll override submit to capture durations: create wrapper
    original_submit = gui.pool.submit

    def wrapped_submit_with_duration(task_callable, duration_ms=None):
        # use original to get tid, but original expects only callable. We'll call it and then store duration.
        tid = original_submit(task_callable)
        if duration_ms is None:
            duration_ms = 700
        task_duration_map[tid] = duration_ms
        return tid

    gui.pool.submit = wrapped_submit_with_duration

    # start main loop
    root.mainloop()

"""
v9_timeline.py
Version 9: Simple Thread Timeline Visualization

Run:
    python v9_timeline.py
"""
import threading
from queue import Queue, Empty
import time
import tkinter as tk
from tkinter import scrolledtext, messagebox
from datetime import datetime
import random

# -----------------------------
# ThreadPool (workers only send GUI messages)
# -----------------------------
class ThreadPool:
    def __init__(self):
        self.tasks = Queue()
        self.workers = []           # list of (Thread, index)
        self.stop_event = threading.Event()
        self.lock = threading.Lock()
        self.next_task_id = 1

    def create(self, n, gui_queue=None):
        if self.workers:
            return
        self.stop_event.clear()
        for i in range(n):
            t = threading.Thread(target=self._worker_loop, args=(i, gui_queue), daemon=True)
            t.start()
            self.workers.append((t, i))

    def add_worker(self, gui_queue=None):
        idx = len(self.workers)
        t = threading.Thread(target=self._worker_loop, args=(idx, gui_queue), daemon=True)
        t.start()
        self.workers.append((t, idx))
        return idx

    def remove_worker(self):
        if not self.workers:
            return False
        # signal: put None so one worker exits
        self.tasks.put(None)
        return True

    def submit(self, task_callable):
        with self.lock:
            tid = self.next_task_id
            self.next_task_id += 1
        self.tasks.put((tid, task_callable))
        return tid

    def _worker_loop(self, worker_index, gui_queue):
        while not self.stop_event.is_set():
            try:
                item = self.tasks.get(timeout=0.2)
            except Empty:
                continue
            if item is None:
                self.tasks.task_done()
                break
            task_id, task_callable = item
            # signal GUI that task started (include estimated duration if available)
            if gui_queue:
                # Worker doesn't know duration, but we send a "start" before execution.
                gui_queue.put(("task_started", task_id, worker_index, timestamp()))
            try:
                task_callable()
            except Exception as e:
                if gui_queue:
                    gui_queue.put(("log", timestamp(), f"Task {task_id} error: {e}"))
            # signal GUI that task finished
            if gui_queue:
                gui_queue.put(("task_finished", task_id, worker_index, timestamp()))
            self.tasks.task_done()

    def shutdown(self):
        self.stop_event.set()
        # send sentinel for each worker to exit quickly
        for _ in self.workers:
            self.tasks.put(None)
        for t, _ in self.workers:
            t.join()
        self.workers.clear()

# -----------------------------
# Helpers
# -----------------------------
def timestamp():
    return datetime.now().strftime("%H:%M:%S")

def make_sleep_task(duration_ms):
    """Return a callable that sleeps for duration_ms milliseconds."""
    def task():
        time.sleep(duration_ms / 1000.0)
    return task

def color_for_index(i):
    palette = ["#3498db","#2ecc71","#f1c40f","#9b59b6","#e67e22","#1abc9c","#e74c3c"]
    return palette[i % len(palette)]

# -----------------------------
# GUI: includes timeline visualization
# -----------------------------
class TimelineGUI:
    def __init__(self, root):
        self.root = root
        root.title("Thread Timeline Visualizer - v9")
        root.geometry("980x620")
        self.gui_queue = Queue()
        self.pool = ThreadPool()

        # visual bookkeeping
        self.timeline_lane_height = 28
        self.timeline_margin = 6
        self.lanes = []               # one lane per worker: dicts with start_x (next x), canvas ids
        self.active_bars = {}         # task_id -> bar info {'rect', 'lane', 'start_x', 'target_width'}
        self.bar_speed_px_per_tick = 5   # growth speed (visual); not tied to real time exactly
        self.anim_tick_ms = 80

        # queued visuals (small boxes)
        self.queued_visuals = {}
        self.visual_order = []

        # Build UI
        self._build_ui()

        # Poll GUI queue
        self.root.after(120, self._process_gui_queue)
        self.root.after(self.anim_tick_ms, self._step_bars)

        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

    def _build_ui(self):
        # Left controls
        left = tk.Frame(self.root, width=300, bg="#f6f7f9")
        left.pack(side="left", fill="y", padx=8, pady=8)

        tk.Label(left, text="Thread Timeline Controller", font=("Arial", 14, "bold"), bg="#f6f7f9").pack(pady=(6,12))

        tk.Label(left, text="Initial workers:", bg="#f6f7f9").pack(anchor="w", padx=8)
        self.init_workers_entry = tk.Entry(left, width=8)
        self.init_workers_entry.insert(0, "4")
        self.init_workers_entry.pack(padx=8, pady=(0,8))

        self.create_btn = tk.Button(left, text="Create Pool", bg="#28a745", fg="white", width=18, command=self._create_pool)
        self.create_btn.pack(padx=8, pady=4)

        dynf = tk.Frame(left, bg="#f6f7f9")
        dynf.pack(pady=6)
        tk.Button(dynf, text="Add Worker", width=10, command=self._add_worker).pack(side="left", padx=6)
        tk.Button(dynf, text="Remove Worker", width=12, command=self._remove_worker).pack(side="left", padx=6)

        tk.Label(left, text="Task duration (ms):", bg="#f6f7f9").pack(anchor="w", padx=8, pady=(8,0))
        self.dur_scale = tk.Scale(left, from_=100, to=3000, orient="horizontal", length=220, bg="#f6f7f9")
        self.dur_scale.set(700)
        self.dur_scale.pack(padx=8, pady=(0,8))

        tk.Button(left, text="Add Task", bg="#007bff", fg="white", width=18, command=self._add_task).pack(padx=8, pady=6)

        self.lbl_pool = tk.Label(left, text="Pool: Not created", bg="#f6f7f9")
        self.lbl_pool.pack(padx=8, pady=(12,2))
        self.lbl_workers = tk.Label(left, text="Workers: 0", bg="#f6f7f9")
        self.lbl_workers.pack(padx=8, pady=2)
        self.lbl_queued = tk.Label(left, text="Queued: 0", bg="#f6f7f9")
        self.lbl_queued.pack(padx=8, pady=2)

        # Right: timeline canvas + log
        right = tk.Frame(self.root, bg="#ffffff")
        right.pack(side="right", expand=True, fill="both", padx=8, pady=8)

        tk.Label(right, text="Timeline (per-thread lanes):", bg="#ffffff", font=("Arial", 12)).pack(anchor="nw")
        self.timeline_canvas = tk.Canvas(right, height=250, bg="#ffffff", highlightthickness=1, highlightbackground="#ddd")
        self.timeline_canvas.pack(fill="x", padx=6, pady=(6,8))

        tk.Label(right, text="Queued Tasks (visual):", bg="#ffffff", font=("Arial", 12)).pack(anchor="nw")
        self.queue_canvas = tk.Canvas(right, height=80, bg="#fbfbfb", highlightthickness=1, highlightbackground="#eee")
        self.queue_canvas.pack(fill="x", padx=6, pady=(6,8))

        tk.Label(right, text="Live Log:", bg="#ffffff", font=("Arial", 12)).pack(anchor="nw")
        self.log = scrolledtext.ScrolledText(right, state="disabled", height=12)
        self.log.pack(fill="both", expand=True, padx=6, pady=(6,0))

    # ---------------------
    # Pool / UI handlers
    # ---------------------
    def _create_pool(self):
        if self.pool.workers:
            messagebox.showinfo("Info", "Pool already created")
            return
        try:
            k = int(self.init_workers_entry.get())
            assert k > 0
        except Exception:
            messagebox.showerror("Error", "Enter positive integer for workers")
            return
        self.pool.create(k, gui_queue=self.gui_queue)
        self._setup_lanes(k)
        self.create_btn.config(state="disabled")
        self.lbl_pool.config(text="Pool: Running")
        self.lbl_workers.config(text=f"Workers: {k}")
        self._log(f"{timestamp()} - Pool created ({k} workers)")

    def _add_worker(self):
        if not self.pool.workers:
            messagebox.showwarning("Warning", "Create pool first")
            return
        idx = self.pool.add_worker(gui_queue=self.gui_queue)
        self._setup_lanes(len(self.pool.workers))
        self.lbl_workers.config(text=f"Workers: {len(self.pool.workers)}")
        self._log(f"{timestamp()} - Worker {idx} added")

    def _remove_worker(self):
        if not self.pool.workers:
            messagebox.showwarning("Warning", "No workers to remove")
            return
        if self.pool.remove_worker():
            self._log(f"{timestamp()} - Removal signal sent to a worker")

    def _add_task(self):
        if not self.pool.workers:
            messagebox.showwarning("Warning", "Create pool first")
            return
        dur = self.dur_scale.get()
        tid = self.pool.submit(make_sleep_task(dur))
        self._append_queue_box(tid)
        self.lbl_queued.config(text=f"Queued: {len(self.visual_order)}")
        self._log(f"{timestamp()} - Task {tid} queued (duration {dur} ms)")

    def _shutdown(self):
        if self.pool.workers:
            self.pool.shutdown()
        self._log(f"{timestamp()} - Pool shutdown (manual)")

    # ---------------------
    # Timeline lanes & bars
    # ---------------------
    def _setup_lanes(self, count):
        # clear canvas and recompute lanes
        self.timeline_canvas.delete("all")
        self.lanes.clear()
        height = self.timeline_canvas.winfo_height() or 250
        lane_h = self.timeline_lane_height
        for i in range(count):
            y0 = self.timeline_margin + i * (lane_h + self.timeline_margin)
            y1 = y0 + lane_h
            # background rect for lane
            lane_bg = self.timeline_canvas.create_rectangle(0, y0, 1000, y1, fill="#f8f9fb", outline="")
            # lane label
            self.timeline_canvas.create_text(6, (y0+y1)/2, anchor="w", text=f"W{i}", font=("Arial", 9, "bold"))
            # next x start for new bars
            lane_info = {'index': i, 'next_x': 40, 'y0': y0, 'y1': y1}
            self.lanes.append(lane_info)

    def _start_bar_for_task(self, task_id, worker_index, duration_ms):
        """Create a new bar on the worker lane for the task and track it."""
        if worker_index >= len(self.lanes):
            return
        lane = self.lanes[worker_index]
        sx = lane['next_x']
        sy0 = lane['y0'] + 4
        sy1 = lane['y1'] - 4
        # initial tiny bar
        rect = self.timeline_canvas.create_rectangle(sx, sy0, sx+4, sy1, fill=color_for_index(worker_index), outline="")
        # store expected pixel target based on duration (simple scale: pixels per ms)
        pixels_per_ms = 0.06  # tweak for visible growth; simple mapping
        target_width = max(8, int(duration_ms * pixels_per_ms))
        self.active_bars[task_id] = {'rect': rect, 'lane': worker_index, 'current_w': 4, 'target_w': target_width, 'sx': sx}
        # reserve space for next bar (leave small gap)
        lane['next_x'] += target_width + 8

    def _grow_bars_tick(self):
        # increase each active bar by bar_speed_px_per_tick until target reached
        to_remove = []
        for tid, b in list(self.active_bars.items()):
            grow = self.bar_speed_px_per_tick
            if b['current_w'] >= b['target_w']:
                continue
            new_w = min(b['target_w'], b['current_w'] + grow)
            x1 = b['sx'] + new_w
            # update rectangle coords
            self.timeline_canvas.coords(b['rect'], b['sx'], self.lanes[b['lane']]['y0'] + 4, x1, self.lanes[b['lane']]['y1'] - 4)
            b['current_w'] = new_w
        # done (no removal here; finish when task_finished arrives)

    def _step_bars(self):
        # animate growth
        self._grow_bars_tick()
        self.root.after(self.anim_tick_ms, self._step_bars)

    # ---------------------
    # Queue visual (small boxes)
    # ---------------------
    def _append_queue_box(self, task_id):
        x = 8 + len(self.visual_order) * 54
        if len(self.visual_order) >= 10:
            # simple behavior: pop oldest visual
            old = self.visual_order.pop(0)
            if old in self.queued_visuals:
                r, t = self.queued_visuals.pop(old)
                try:
                    self.queue_canvas.delete(r); self.queue_canvas.delete(t)
                except Exception:
                    pass
            # shift left remaining
            for i, tid in enumerate(self.visual_order):
                r, t = self.queued_visuals[tid]
                tx = 8 + i * 54
                self.queue_canvas.coords(r, tx, 10, tx + 46, 70)
                self.queue_canvas.coords(t, tx + 23, 40)
            x = 8 + len(self.visual_order) * 54
        rect = self.queue_canvas.create_rectangle(x, 10, x + 46, 70, fill="#ffd966", outline="#c79b3a")
        txt = self.queue_canvas.create_text(x + 23, 40, text=str(task_id))
        self.queued_visuals[task_id] = (rect, txt)
        self.visual_order.append(task_id)

    def _remove_queue_box(self, task_id):
        if task_id in self.queued_visuals:
            r, t = self.queued_visuals.pop(task_id)
            try:
                self.queue_canvas.delete(r); self.queue_canvas.delete(t)
            except Exception:
                pass
            if task_id in self.visual_order:
                self.visual_order.remove(task_id)
                for i, tid in enumerate(self.visual_order):
                    r2, t2 = self.queued_visuals[tid]
                    nx = 8 + i * 54
                    self.queue_canvas.coords(r2, nx, 10, nx + 46, 70)
                    self.queue_canvas.coords(t2, nx + 23, 40)
    # GUI queue processing (messages from workers)
 
    def _process_gui_queue(self):
        try:
            while True:
                msg = self.gui_queue.get_nowait()
                if not isinstance(msg, tuple) or not msg:
                    continue
                kind = msg[0]
                if kind == "log":
                    _, tstr, text = msg
                    self._log(f"{tstr} - {text}")
                elif kind == "task_started":
                    _, task_id, widx, tstart = msg
                    # when worker picks the task, remove from queued visuals and create timeline bar
                    self._remove_queue_box(task_id)
                    self.lbl_queued.config(text=f"Queued: {len(self.visual_order)}")
                    
                    duration_ms = task_duration_map.pop(task_id, 700)
                    self._start_bar_for_task(task_id, widx, duration_ms)
                    self._log(f"{timestamp()} - Task {task_id} started on W{widx} (dur {duration_ms}ms)")
                elif kind == "task_finished":
                    _, task_id, widx, tend = msg
                    # when finished, we can mark bar as complete (set full width immediately)
                    if task_id in self.active_bars:
                        b = self.active_bars[task_id]
                        # set to final width instantly
                        final = b['sx'] + b['target_w']
                        self.timeline_canvas.coords(b['rect'], b['sx'], self.lanes[b['lane']]['y0'] + 4, final, self.lanes[b['lane']]['y1'] - 4)
                        # optionally remove from active_bars to stop further growth
                        del self.active_bars[task_id]
                    self._log(f"{timestamp()} - Task {task_id} finished on W{widx}")
                self.gui_queue.task_done()
        except Empty:
            pass
        self.root.after(120, self._process_gui_queue)

    # Logging helper
    def _log(self, s):
        self.log.config(state="normal")
        self.log.insert("end", s + "\n")
        self.log.see("end")
        self.log.config(state="disabled")

    def _on_close(self):
        if self.pool.workers:
            if messagebox.askyesno("Confirm", "Pool is running. Shutdown and exit?"):
                self.pool.shutdown()
            else:
                return
        self.root.destroy()

task_duration_map = {}


if __name__ == "__main__":
    root = tk.Tk()
    gui = TimelineGUI(root)
    
    original_submit = gui.pool.submit

    def wrapped_submit_with_duration(task_callable, duration_ms=None):
        # use original to get tid, but original expects only callable. We'll call it and then store duration.
        tid = original_submit(task_callable)
        if duration_ms is None:
            duration_ms = 700
        task_duration_map[tid] = duration_ms
        return tid

    gui.pool.submit = wrapped_submit_with_duration

    # start main loop
    root.mainloop() 


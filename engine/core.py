import tkinter as tk
import time
from .entity import Entity


class Engine:
    """A very small 2D engine using Tkinter Canvas.

    Usage: Engine(scene).run()
    Scene must implement update(dt) and draw(canvas).
    """

    def __init__(self, scene, title="Engine - Scene"):
        self.scene = scene
        self.root = tk.Toplevel() if tk._default_root else tk.Tk()
        self.root.title(title)
        self.canvas = tk.Canvas(self.root, width=800, height=600, bg="#222")
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self._running = False
        self._last = time.time()
        
        # Track key states for WASD input
        self.keys_pressed = set()
        self.root.bind("<KeyPress>", self._on_key_press)
        self.root.bind("<KeyRelease>", self._on_key_release)
        self.canvas.focus_set()

    def _on_key_press(self, event):
        self.keys_pressed.add(event.keysym.lower())

    def _on_key_release(self, event):
        self.keys_pressed.discard(event.keysym.lower())

    def run(self):
        self._running = True
        self._last = time.time()
        self._loop()
        # start Tk mainloop if not already running
        if not tk._default_root:
            self.root.mainloop()

    def _loop(self):
        if not self._running:
            return
        now = time.time()
        dt = now - self._last
        self._last = now
        
        # Handle WASD input for player controller
        for entity in self.scene.entities:
            if entity.get("PlayerController"):
                trans = entity.get("Transform")
                if trans:
                    speed = 300 * dt  # 300 pixels per second
                    if 'w' in self.keys_pressed:
                        trans.y -= speed
                    if 's' in self.keys_pressed:
                        trans.y += speed
                    if 'a' in self.keys_pressed:
                        trans.x -= speed
                    if 'd' in self.keys_pressed:
                        trans.x += speed
        
        # update scene
        try:
            self.scene.update(dt)
        except Exception:
            pass
        # clear and draw
        self.canvas.delete("all")
        try:
            self.scene.draw(self.canvas)
        except Exception:
            pass
        # schedule next frame
        self.root.after(8, self._loop)

    def stop(self):
        self._running = False
        try:
            self.root.destroy()
        except Exception:
            pass

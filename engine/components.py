

class Transform:
    def __init__(self, x=0, y=0, rotation=0, sx=1, sy=1):
        self.x = x
        self.y = y
        self.rotation = rotation
        self.sx = sx
        self.sy = sy

    def to_dict(self):
        return {"type": "Transform", "x": self.x, "y": self.y, "rotation": self.rotation, "sx": self.sx, "sy": self.sy}

    @staticmethod
    def from_dict(d):
        return Transform(d.get("x", 0), d.get("y", 0), d.get("rotation", 0), d.get("sx", 1), d.get("sy", 1))


class Sprite:
    def __init__(self, shape="rect", w=50, h=50, color="#4CAF50"):
        self.shape = shape  # rect or oval
        self.w = w
        self.h = h
        self.color = color

    def to_dict(self):
        return {"type": "Sprite", "shape": self.shape, "w": self.w, "h": self.h, "color": self.color}

    @staticmethod
    def from_dict(d):
        return Sprite(d.get("shape", "rect"), d.get("w", 50), d.get("h", 50), d.get("color", "#4CAF50"))


class Physics:
    def __init__(self, vx=0, vy=0, gravity=0):
        """Simple physics component.

        gravity: pixels per second^2 applied to vy each update.
        """
        self.vx = vx
        self.vy = vy
        self.gravity = gravity

    def update(self, dt, transform=None):
        if transform is None:
            return
        # integrate gravity
        self.vy += self.gravity * dt
        transform.x += self.vx * dt
        transform.y += self.vy * dt

    def to_dict(self):
        return {"type": "Physics", "vx": self.vx, "vy": self.vy, "gravity": self.gravity}

    @staticmethod
    def from_dict(d):
        return Physics(d.get("vx", 0), d.get("vy", 0), d.get("gravity", 0))

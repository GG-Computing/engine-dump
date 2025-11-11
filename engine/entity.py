import itertools


class Entity:
    _ids = itertools.count(1)

    def __init__(self, name="Entity"):
        self.id = next(Entity._ids)
        self.name = f"{name}_{self.id}"
        self.components = {}

    def add_component(self, name, comp):
        self.components[name] = comp

    def get(self, name, default=None):
        return self.components.get(name, default)

    def update(self, dt):
        for c in list(self.components.values()):
            if hasattr(c, "update"):
                c.update(dt)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "components": {k: getattr(v, "to_dict", lambda: {})() for k, v in self.components.items()},
        }

    @staticmethod
    def from_dict(d):
        e = Entity(d.get("name", "Entity"))
        e.id = d.get("id", e.id)
        e.components = d.get("components", {})
        return e


class PlayerController(Entity):
    def __init__(self, name="PlayerController"):
        super().__init__(name)
        self.position = [0, 0]  # x, y coordinates
        self.speed = 5  # Movement speed

    def move(self, direction):
        if direction == "up":
            self.position[1] -= self.speed
        elif direction == "down":
            self.position[1] += self.speed
        elif direction == "left":
            self.position[0] -= self.speed
        elif direction == "right":
            self.position[0] += self.speed

    def update(self, dt):
        # Example: Automatically move right every update
        self.move("right")

    def to_dict(self):
        data = super().to_dict()
        data.update({"position": self.position, "speed": self.speed})
        return data

    @staticmethod
    def from_dict(d):
        pc = PlayerController(d.get("name", "PlayerController"))
        pc.position = d.get("position", [0, 0])
        pc.speed = d.get("speed", 5)
        return pc

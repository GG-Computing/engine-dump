class PlayerController:
    def __init__(self):
        self.speed = 5

    def update(self, dt, transform):
        from pynput import keyboard
        keys = keyboard.Controller()

        if keys.pressed("w"):
            transform.y -= self.speed * dt
        if keys.pressed("s"):
            transform.y += self.speed * dt
        if keys.pressed("a"):
            transform.x -= self.speed * dt
        if keys.pressed("d"):
            transform.x += self.speed * dt
class Robot:

    def __init__(self, width: int, height: int):
        self.w = width
        self.h = height
        self.per = 2 * (width - 1 + height - 1)
        self.p = 0
        self.moved = False

    def step(self, num: int) -> None:
        self.moved = True
        self.p = (self.p + num) % self.per

    def getPos(self) -> list[int]:
        p, w, h = self.p, self.w, self.h
        if p <= w - 1:
            return [p, 0]
        p -= w - 1
        if p <= h - 1:
            return [w - 1, p]
        p -= h - 1
        if p <= w - 1:
            return [w - 1 - p, h - 1]
        p -= w - 1
        return [0, h - 1 - p]

    def getDir(self) -> str:
        p, w, h = self.p, self.w, self.h
        if p == 0:
            return "South" if self.moved else "East"
        if p <= w - 1:
            return "East"
        if p <= w - 1 + h - 1:
            return "North"
        if p <= 2 * (w - 1) + h - 1:
            return "West"
        return "South"


# Your Robot object will be instantiated and called as such:
# obj = Robot(width, height)
# obj.step(num)
# param_2 = obj.getPos()
# param_3 = obj.getDir()
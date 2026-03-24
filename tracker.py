import numpy as np

class CentroidTracker:
    def __init__(self):
        self.next_id = 0
        self.objects = {}

    def update(self, boxes):
        """
        Assigns IDs to detected boxes and returns their centers.
        """
        self.objects = {}
        for box in boxes:
            x1, y1, x2, y2 = box
            center = ((x1 + x2)//2, (y1 + y2)//2)
            self.objects[self.next_id] = center
            self.next_id += 1
        return self.objects
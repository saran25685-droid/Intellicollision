import numpy as np

def calculate_distance(p1, p2):
    return np.linalg.norm(np.array(p1) - np.array(p2))

def detect_collision(objects, distance_threshold=80):
    """
    Detects collisions between objects based on their centers.
    objects: list of (id, center) tuples
    distance_threshold: minimum distance to trigger warning
    """
    collision_pairs = []
    for i in range(len(objects)):
        for j in range(i+1, len(objects)):
            id1, center1 = objects[i]
            id2, center2 = objects[j]
            distance = calculate_distance(center1, center2)
            if distance < distance_threshold:
                collision_pairs.append((id1, id2))
    return collision_pairs
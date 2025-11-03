from tqdm.auto import tqdm
import matplotlib.pyplot as plt
import numpy as np


class Point(object):
    phi: float
    r: float
    x: float
    y: float

    def __init__(self, phi: float, r: float) -> None:
        self.phi = phi
        self.r = r
        self.x = r * np.cos(phi)
        self.y = r * np.sin(phi)

    def __repr__(self) -> str:
        return f"Point({self.x:.2f}, {self.y:.2f})"


def triangle_area(point1: Point, point2: Point, point3: Point):
    return abs(
        (
            point1.x * (point2.y - point3.y)
            + point2.x * (point3.y - point1.y)
            + point3.x * (point1.y - point2.y)
        )
        / 2.0
    )


def polygon_area(points):
    area = 0.0
    n = len(points)
    j = n - 1
    for i in range(0, n):
        area += (points[j].x + points[i].x) * (points[j].y - points[i].y)
        j = i  # j is previous vertex to i

    return abs(area / 2.0)


def sample_points(radius=1, n_points=100):
    points = [
        Point(phi=np.random.uniform(0, 2 * np.pi), r=radius) for _ in range(n_points)
    ]
    return points


if __name__ == "__main__":
    n_iter = 10000
    center = Point(0, 0)
    n = [3, 5, 7, 10, 20, 30, 40, 50]
    probas = []
    for n_points in n:
        is_inside = []
        for _ in tqdm(range(n_iter)):
            points = sorted(sample_points(n_points=n_points), key=lambda x: x.phi)
            points.append(points[0])
            areas = [triangle_area(center, a, b) for (a, b) in zip(points, points[1:])]
            poly_area = polygon_area(points[:-1])
            is_inside.append(np.isclose(sum(areas), poly_area))
        probas.append(np.mean(is_inside))

    plt.plot(n, probas)
    plt.show()

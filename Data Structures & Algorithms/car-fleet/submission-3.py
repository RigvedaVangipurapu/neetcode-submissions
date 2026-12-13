from collections import defaultdict
class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        cars = defaultdict(tuple)
        n = len(position)

        for i in range(n):
            cars[position [i]] = (speed[i], (target - position[i])/ speed[i])

        cars = dict(sorted(cars.items(), reverse=True))

        speeds = []
        numfleet = n
        for i in cars.values():  
            if not speeds:
                speeds.append(i[-1])
                continue

            currmin = speeds.pop()
            currtime = i[-1]
            if currmin >= currtime:
                # print(currtime, currmin)
                speeds.append(currmin)
                numfleet -= 1
            else:
                speeds.append(currtime)
        return numfleet


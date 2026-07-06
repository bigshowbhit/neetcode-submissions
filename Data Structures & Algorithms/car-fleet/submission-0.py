class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        carfleetStack = []

        for pos, spd in sorted(zip(position, speed), reverse = True):
            time = (target-pos)/spd

            if not carfleetStack or carfleetStack[-1] < time:
                carfleetStack.append(time)  # that means this current car will take more time than the top car in the stack so a new fleet leader
        
        return len(carfleetStack)
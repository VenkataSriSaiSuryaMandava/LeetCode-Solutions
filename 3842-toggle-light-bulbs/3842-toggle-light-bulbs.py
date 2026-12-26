class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        toggledOn = set()

        for bulb in bulbs:
            if bulb in toggledOn:
                toggledOn.remove(bulb)
            else:
                toggledOn.add(bulb)
        
        return sorted(toggledOn)
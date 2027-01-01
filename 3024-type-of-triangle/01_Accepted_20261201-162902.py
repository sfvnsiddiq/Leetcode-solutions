class Solution:
    # Function to determine the type of triangle based on given sides
    def triangleType(self, nums: List[int]) -> str:
        # Step 1: Check the triangle inequality condition
        if not (nums[0] + nums[1] > nums[2] and nums[0] + nums[2] > nums[1] and nums[2] + nums[1] > nums[0]):
            return "none"  # If the sides do not satisfy the triangle inequality, return "none"

        # Step 2: Check if all sides are equal (equilateral)
        if nums[0] == nums[1] == nums[2]:
            return "equilateral"  # If all sides are equal, return "equilateral"
        elif nums[0] != nums[1] and nums[0] != nums[2] and nums[1] != nums[2]:
            return "scalene"  # If no two sides are equal, return "scalene"

        # Step 3: If not equilateral or scalene, it is isosceles
        return "isosceles"  # Return "isosceles" as the default option
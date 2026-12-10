class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        # Map each value in nums to its current index
        val_to_idx = {val: i for i, val in enumerate(nums)}

        for old_val, new_val in operations:
            # 1. Find where old_val currently lives
            idx = val_to_idx[old_val]

            # 2. Replace it with new_val in the array
            nums[idx] = new_val

            # 3. Update the map so new_val points to that index
            val_to_idx[new_val] = idx

        return nums
        

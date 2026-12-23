# place one pointer at the left(beginning) and one at the right(end)
# swap elements at left and right
# recuresively repeat the process on the smaller inner portion by moving left to forward (left+1) and right to backward(right-1)
# stop(base case) - when left meets or crosses right every pair has been swapped
def recarr(arr , left , right):
    if left >= right:
        return 
    arr[left] , arr[right] = arr[right] , arr[left]
    recarr(arr , left+1 , right-1)

nums = [1,2,3,4,5]
recarr(nums , 0 , len(nums)-1)
print(nums)
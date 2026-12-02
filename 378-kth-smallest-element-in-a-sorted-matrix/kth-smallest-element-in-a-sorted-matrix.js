/**
 * @param {number[][]} matrix
 * @param {number} k
 * @return {number}
 */
var kthSmallest = function(matrix, k) {

    let arr = []
    let i = 0
    var recur = function(arr, i){
        if(i <= matrix.length-1){
            arr = [...arr, ...matrix[i]]
            return recur(arr, i+1)
        }
        return arr.sort((a,b) => a-b)
    }
    let result = recur(arr,i) 
    return result[k-1]
};
/**
 * @param {number[][]} matrix
 * @return {void} Do not return anything, modify matrix in-place instead.
 */
var setZeroes = function(matrix) {
    const copy = structuredClone(matrix)
    for(let r = 0; r < matrix.length; r++){
        for(let c = 0; c < matrix[0].length;c++){
            if(matrix[r][c] === 0 && copy[r][c] === 0){
                matrix[r].fill(0)
                for(let i = 0; i < matrix.length;i++){
                    matrix[i][c] = 0
                }
            }

        }
    
    }
    return
};
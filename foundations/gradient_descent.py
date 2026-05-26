class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        final:float=init
        

        for i in range(iterations): 
            derivative:float=2*final
            final=final-derivative*learning_rate

        return round(final,5)


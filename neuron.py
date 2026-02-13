class Neuron:
    def __init__(self, weights, bias):
        self.weights=weights
        self.bias= bias


    def forward(self, input):
        k=0
        for i in range(len(self.weights)) :
            k += input[i] * self.weights[i]

        k+=self.bias
        
        return k



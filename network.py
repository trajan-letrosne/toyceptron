from layer import Layer
from math import exp

def act_sigmoid(x):
    return 1 / (1 + exp(-x))

class Network:
    def __init__(self,input_size, activation):
        self.input_size=input_size
        self.activation=activation
        self.layers=[]

    def add(self, weights, biases):
        layer = Layer(weights, biases)
        self.layers.append(layer)
        return self.layers

    
    def feedforward(self, x):
        for layer in self.layers:
            result=layer.forward(x)
            x=[act_sigmoid(o) for o in result]
        return x
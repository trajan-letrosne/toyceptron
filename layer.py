
from neuron import Neuron

class Layer:

    def __init__(self, weights_list=[], biases_list=[]):
        self.weights_list = weights_list
        self.biases_list = biases_list
   

    def forward(self, x):
        self.neurons=[]
        for i in range(len(self.biases_list)):
            k = Neuron(self.weights_list[i], self.biases_list[i])
            self.neurons.append(k)
 
        # neurons=[]
        # for i in self.biases_list:
        #     neurons[i] = Neuron (self.weights_list[i], self.biais_list)
        result=[]
        for i in range(len(self.neurons)):
            result.append(self.neurons[i].forward(x))
        return result

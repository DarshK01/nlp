# Install first: pip install numpy matplotlib seaborn hmmlearn
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from hmmlearn import hmm

states = ["Rainy", "Cloud", "Sunny"]
n_states = len(states)
print("Number of hidden states:", n_states)
observations = ["Happy", "Sad"]
n_observations = len(observations)
print("Number of observations:", n_observations)

state_probability = np.array([0.2, 0.3, 0.5])
print("State probability:", state_probability)
transition_probability = np.array([[0.5, 0.3, 0.2], [0.4, 0.2, 0.4], [0.0, 0.3, 0.7]])
print("Transition probability:", transition_probability)
emission_probability = np.array([[0.9, 0.1], [0.6, 0.4], [0.2, 0.8]])
print("Emission probability:", emission_probability)

model = hmm.CategoricalHMM(n_components=n_states)
model.startprob_ = state_probability
model.transmat_ = transition_probability
model.emissionprob_ = emission_probability

observations_sequence = np.array([1, 1, 0]).reshape(-1, 1)
observations = ["Happy", "Sad"]
for i in observations_sequence:
    if i == 1:
        print(observations[0])
    else:
        print(observations[1])

hidden_states = model.predict(observations_sequence)
print("Most Likely hidden states:", hidden_states)
for i in hidden_states:
    if hidden_states[i] == 1:
        print(states[0])
    else:
        print(states[1])

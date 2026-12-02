# Unit: Reinforcement Learning

## 1. Introduction to Reinforcement Learning (RL)

- **Reinforcement Learning:** A type of machine learning where an agent learns by interacting with an environment and receiving rewards or penalties.
- The main goal is to maximize the total cumulative reward over time.

### Key Components
- **Agent:** Learner or decision-maker.
- **Environment:** World in which the agent operates.
- **State (S):** Current situation of the agent.
- **Action (A):** Decision taken by the agent.
- **Reward (R):** Feedback received after taking an action.
- **Policy (π):** Strategy used by the agent to select actions.

### Working
1. Agent observes the current state.
2. Agent selects an action.
3. Environment returns a reward and next state.
4. Agent learns from the feedback.

---

## 2. Introduction to Q-Learning

- Q-Learning is a **model-free, off-policy reinforcement learning algorithm**.
- It learns the optimal action-value function Q(s,a).
- Q-value represents the expected future reward for taking action 'a' in state 's'.

### Q-Learning Update Formula

Q(s,a) = Q(s,a) + α [r + γ max Q(s',a') - Q(s,a)]

Where:
- α = Learning rate (how quickly the agent learns).
- γ = Discount factor.
- r = Immediate reward.
- s' = Next state.
- max Q(s',a') = Maximum future Q-value.

**Relevance:** Used to learn the best actions through repeated interaction without knowing the environment in advance.

---

## 3. Temporal Difference (TD) Learning

- TD Learning is a reinforcement learning method that updates predictions using the difference between current estimates and new estimates.
- It learns from experience without waiting until the end of an episode.
- It combines ideas from Dynamic Programming and Monte Carlo methods.

### TD(0) Update Formula

V(s) = V(s) + α [r + γV(s') - V(s)]

Where:
- V(s) = Current state value.
- r = Immediate reward.
- V(s') = Estimated value of next state.
- α = Learning rate.
- γ = Discount factor.

### TD Error

δ = r + γV(s') - V(s)

- TD Error measures the difference between the estimated and updated value.
- A positive error increases the current value estimate; a negative error decreases it.

---

## 4. SARSA Algorithm (On-Policy Learning)

- SARSA stands for **State, Action, Reward, State, Action**.
- It is an on-policy reinforcement learning algorithm.
- It learns the value of the policy that the agent is currently following.
- It updates Q-values using the actual next action selected by the current policy.

### SARSA Update Formula

Q(s,a) = Q(s,a) + α [r + γQ(s',a') - Q(s,a)]

### Working
1. Observe current state (s).
2. Select action (a) using the current policy.
3. Perform action and receive reward (r).
4. Observe next state (s').
5. Select next action (a').
6. Update Q-value and repeat.

**Q-Learning vs SARSA**

| Q-Learning | SARSA |
|---|---|
| Off-policy | On-policy |
| Uses maximum next Q-value | Uses actual next action |
| Learns optimal greedy policy | Learns current policy |
| More optimistic about future rewards | Considers actual exploration behaviour |

---

## 5. Exploration vs Exploitation Trade-off

- **Exploration:** Trying new actions to discover better rewards.
- **Exploitation:** Choosing the best-known action to maximize rewards.

### Epsilon-Greedy Strategy
- With probability ε, choose a random action (exploration).
- With probability 1-ε, choose the best-known action (exploitation).

**Importance:** Balances discovering new strategies and using already learned knowledge.

---

## 6. Discount Factor (γ)

- Discount factor determines the importance of future rewards compared to immediate rewards.
- Its value generally lies between 0 and 1.

### Implications

| Discount Factor | Meaning |
|---|---|
| γ = 0 | Only immediate rewards matter. |
| γ close to 0 | Short-term rewards are preferred. |
| γ close to 1 | Future rewards are also highly important. |
| γ = 1 | Future rewards are not discounted (for suitable finite-horizon problems). |

### Discounted Return Formula

G(t) = R(t+1) + γR(t+2) + γ²R(t+3) + ...

**Importance:** Controls whether an agent focuses on short-term or long-term rewards.

---

## 7. Policy Iteration

- Policy Iteration is a Dynamic Programming method used to find an optimal policy.
- It repeatedly performs policy evaluation and policy improvement.

### Two Main Steps

**1. Policy Evaluation**
- Calculates the value function for the current policy.
- Determines how good each state is when following that policy.

Formula:

Vπ(s) = Σa π(a|s) Σs' P(s'|s,a) [R(s,a,s') + γVπ(s')]

**2. Policy Improvement**
- Improves the policy by selecting actions that provide higher expected rewards.
- Repeats evaluation and improvement until the policy becomes stable.

### Working

Policy → Policy Evaluation → Policy Improvement → Updated Policy → Repeat

**Relevance:** Finds an optimal policy through repeated evaluation and improvement.

---

## 8. Value Iteration

- Value Iteration is a Dynamic Programming algorithm used to find the optimal value function and policy.
- It directly updates state values using the Bellman Optimality Equation.

### Bellman Optimality Equation

V*(s) = max_a Σs' P(s'|s,a) [R(s,a,s') + γV*(s')]

Where:
- V*(s) = Optimal value of state.
- P(s'|s,a) = Probability of reaching next state.
- R(s,a,s') = Immediate reward.
- γ = Discount factor.

### Working
1. Initialize state values.
2. Update each state using the Bellman optimality equation.
3. Repeat until values converge.
4. Select the action with the highest expected value to obtain the optimal policy.

**Policy Extraction:**

π*(s) = argmax_a Σs' P(s'|s,a) [R(s,a,s') + γV*(s')]

### Policy Iteration vs Value Iteration

| Policy Iteration | Value Iteration |
|---|---|
| Has policy evaluation and improvement | Directly updates values |
| Evaluation may require multiple iterations | Uses Bellman optimality updates |
| Improves policy after evaluation | Extracts policy after convergence |

---

## 9. Advantages of TD(0) over Monte Carlo Methods

### Monte Carlo (MC) Learning
- Learns from complete episodes.
- Updates values after an episode finishes.
- Uses actual returns to estimate state values.

### Advantages of TD(0)

1. **No need to wait:** Updates after every step instead of waiting for the complete episode.
2. **Works with continuing tasks:** Can learn even when episodes do not terminate.
3. **Faster updates:** Learns continuously from experience.
4. **Less memory requirement:** Does not need to store complete episodes.
5. **Bootstrapping:** Uses estimated values of future states to update current values.

### TD(0) vs Monte Carlo

| TD(0) | Monte Carlo |
|---|---|
| Updates after every step | Updates after complete episode |
| Uses estimated future values | Uses actual episode returns |
| Uses bootstrapping | No bootstrapping |
| Works with continuing tasks | Requires complete episodes |

---

## 10. Actor-Critic Methods

- Actor-Critic is a reinforcement learning approach that combines policy-based and value-based learning.
- It consists of two main components: Actor and Critic.

### Architecture

**1. Actor**
- Learns and selects actions.
- Represents the policy π(a|s).
- Improves the policy based on feedback.

**2. Critic**
- Evaluates the actions taken by the Actor.
- Estimates the value function V(s).
- Provides feedback to improve the Actor.

### Working

1. Actor observes the current state.
2. Actor selects an action.
3. Environment returns reward and next state.
4. Critic evaluates the action using TD error.
5. Actor updates its policy using the Critic's feedback.

### TD Error

δ = r + γV(s') - V(s)

### Advantages
- Combines benefits of value-based and policy-based methods.
- Learns both policy and value function.
- Can handle continuous action spaces.
- Often provides more stable learning than using a policy gradient without a value baseline.
- Actor improves action selection while Critic evaluates performance.

---

## Important Formula Revision

| Concept | Formula |
|---|---|
| Q-Learning | Q(s,a) ← Q(s,a) + α[r + γ max Q(s',a') - Q(s,a)] |
| SARSA | Q(s,a) ← Q(s,a) + α[r + γQ(s',a') - Q(s,a)] |
| TD(0) | V(s) ← V(s) + α[r + γV(s') - V(s)] |
| TD Error | δ = r + γV(s') - V(s) |
| Discounted Return | G(t) = Σ γ^k R(t+k+1) |
| Bellman Optimality | V*(s) = max_a Σs' P(s'|s,a)[R + γV*(s')] |

## Important Theory Questions

1. Define Reinforcement Learning and explain its components.
2. Explain Q-Learning with its update equation.
3. What is Temporal Difference Learning? Explain TD(0).a
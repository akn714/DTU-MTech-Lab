# Falcon – Federated Incremental Learning Framework for Intrusion Detection in Heterogeneous Consumer-Centric IoT

#### The problem is that traditional intrusion detection systems struggle with three things:
1. Privacy: Different companies and devices cannot freely share their raw network traffic.
2. Class imbalance: Normal traffic is very common, whereas attack traffic is relatively rare.
3. New attacks: Attack patterns continuously evolve, so an old model may fail to recognize new attacks.

**The main idea:** Build a collaborative intrusion detection system that protects data privacy, handles imbalanced traffic, and learns new attacks without forgetting old ones.

#### Federated Learning
![federated_learning](imgs/federated_learning.png)

#### Incremental Learning
Incremental Learning means teaching an already-trained model to recognize new classes or patterns without training it from scratch.

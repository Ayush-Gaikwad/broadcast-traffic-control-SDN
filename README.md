
# SDN Mininet Based Simulation Project – Orange Problem

## Goal
Implement an SDN-based solution using Mininet and an OpenFlow controller that demonstrates:
- Controller–switch interaction
- Flow rule design (match–action)
- Network behavior observation

## Tools Used
- Mininet
- POX Controller
- Ubuntu (VM)
- Oracle VirtualBox

## Topology
Tree topology:
        s1
      /    \
    s2      s3
   /  \    /  \
  h1  h2  h3  h4

## Execution Steps

### 1. Start POX Controller
```
cd pox
./pox.py log.level --DEBUG forwarding.l2_learning
```

### 2. Run Mininet Topology
```
sudo python3 topology.py
```

### 3. Test Connectivity
Inside Mininet CLI:
```
pingall
```

### 4. Broadcast Detection
```
h1 ping -b 10.0.0.255
```

### 5. View Flow Table
```
sh ovs-ofctl dump-flows s1
```

### 6. Install Selective Forwarding Rule
```
sh ovs-ofctl add-flow s1 priority=10,in_port=1,actions=output:2
```

### 7. Validate Improvement
Run again:
```
pingall
```

## Expected Output
- Successful host communication (0% packet loss)
- Flow rules visible in switch table
- Broadcast traffic observed
- Selective forwarding rule applied

## Screenshots (Proof of Execution)
Include screenshots of:
- Mininet topology start
- nodes command
- net command
- pingall result
- broadcast ping
- flow table

## Conclusion
The project demonstrates how SDN controllers interact with switches to manage traffic flow, detect broadcast packets, and implement selective forwarding rules in a simulated network environment.

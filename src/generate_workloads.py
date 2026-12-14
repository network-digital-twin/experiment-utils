import json
import os
import math
import random
import numpy as np
from tqdm import tqdm


routing_name = "star16"
topology_name = "start_topo16_100000000000"

B = 12_500_000_000 # BYTES

# name of produces workload file
out_name = f'traces/trace_{routing_name}'       
# path to switch config files for topology                 
config_path = os.getcwd() + f'/topologies/{routing_name}/'       
# path to file containing topology
data_path = f'data/{topology_name}.json'


#########################
configs = os.listdir(config_path)

with open(data_path,'r') as f:
    data = json.load(f)

nodes = {}
for node in data['nodeList']:
    nodes[node['id']] = node

sources = [] # access
destinations = [] # kernel or mixed 

for config in configs:
    id = int(config.split('.')[0])
    
    if nodes[id]['deviceLevel'] == "Access":
        sources.append(id)
    else:
        destinations.append(id) 

print("num src:",len(sources), "|| num dests:",len(destinations))


#########################
FLOW_THROUGHPUT = B                     # BYTES PER SECOND
SIMULATION_TIME = 100_000_000               # Ns
PAIRS_PER_SRC = {'mu': 1, 'sigma': 0}   # NORMAL DIST
MSG_SIZE = 50_000                       # BYTES
PACKET_SIZE = 1400                      # BYTES
BANDWIDTH = 12_500_000_000                  # BYTES
PRIO_LEVELS = 3                         # QOS PRIORITIES

s_to_ns = lambda x : int(x * math.pow(10,9))
ns_to_s = lambda x : x * math.pow(10,-9)


#########################
parameters = (f"FLOW_THROUGHPUT_{FLOW_THROUGHPUT}__"
          f"SIMULATION_TIME_{SIMULATION_TIME}__"
          #f"PAIRS_PER_SRC_{tuple(PAIRS_PER_SRC.values())}__"
          f"MSG_SIZE_{MSG_SIZE}__"
          f"PACKET_SIZE_{PACKET_SIZE}__"
          f"BANDWIDTH_{BANDWIDTH}__"
          f"PRIO_LEVELS_{PRIO_LEVELS}")

print(parameters)

#########################
# generate flows
def generate_flows():
    flows = {}
    for src in sources:
        num_pairs = int(random.normalvariate(**PAIRS_PER_SRC))
        while num_pairs <= 0:
            num_pairs = int(random.normalvariate(**PAIRS_PER_SRC))
        
        flows[src] = random.sample(destinations, k=num_pairs)
        
    return flows

flows = generate_flows()

#########################
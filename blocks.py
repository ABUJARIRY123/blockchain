import hashlib
import time

class Block:
    def __init__(self, index, timestamp, data, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = 0
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = (f"{self.index}{self.timestamp}{self.data}{self.previous_hash}{self.nonce}")
        return hashlib.sha256(block_string.encode()).hexdigest()

    def mine_block(self. difficulty):
        while self.hash[:difficulty] != "0" * difficulty:
            self.nonce += 1
            self.hash = self.calculate_hash()
        print(f"Block mined: {self.hash}")

class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]
        self.difficulty = 4 #Can be adjested to make the mining faster or slower

    def create_genesis_block(self):
        return Block(index:0, time.time(), data: "Genesis Block", previous_hash: "0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self,new_block):
        new_block.previous_hash = self.get_latest_block().hash
        new_block.mine_block(self.difficulty)
        self.chain.append(new_block)

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i-1]

            if current.hash != current.calculate_hash():
                return False
            
            if current.previous_hash != previous_hash:
                return False
        
        return True


#Instatienting the blockchain
my_chain = Blockchain()


#Add new block
print("Mining block 1...")
my_chain.add_block(Block(index:1, time.time(), data:"Block 1 Data", previous_hash:""))


print("Mining block 2...")
my_chain.add_block(Block(index:2, time.time(), data:"Block 2 Data", previous_hash:""))


#Validating the chain
print("Blockchain valid?", my_chain.is_chain_valid())

print("Printing full block with the detals:", my_chain.chain)
import random 
 
def write_test(filename, n, edges, targets): 
    with open(filename, 'w') as f: 
        f.write(f"{n}\n") 
        for u, v in edges: 
            f.write(f"{u} {v}\n") 
        f.write(" ".join(map(str, targets)) + "\n") 
 
if __name__ == "__main__": 
    write_test("test_cases/1.in", 3, [(1,2), (1,3)], [0,0,0]) 
    print("Test cases generated!") 

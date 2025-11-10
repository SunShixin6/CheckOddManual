"""
首先，我们没有办法使用现在已经转换为sc2的式子，因为转换的过程中我们引入了辅助谓词c,并且令not c的weight是-1原因是wfomc结果可以互相抵消。所以只能使用原始的式子，也就是 全称量词 里面含有计数量词。而现在的代码支持cc和c2，但是必须要求是sc2才行。所以，需要找一个方法把fo2转为sc2, 并且不使用辅助谓词。这样好像目前没有现成的方法。


目标：使用 Ganak 计算 m-odd-degree-graph-origin.wfomcs 这个公式的模型数量。
核心障碍：公式中包含 ∀X: (... ∃_{1 mod 2} Y: ...) 这样的结构，即全称量词内部嵌套了计数量词。
工具限制：Ganak（以及许多类似的工具）通常需要一个“扁平化”的输入格式，比如 SC2 (Skolemized Conjunctive form with 2 variables)，它不直接支持这种嵌套的复杂量词。
失败的尝试：通过引入带负权的辅助谓词 c 来进行转换，虽然在WFOMC的理论框架下可以做到等价，但这不“纯粹”，或者说你希望找到一个不依赖这种技巧的、更直接的转换方法。
"""
    
"""
问题分析：我们要找什么？
我们要找的是满足以下所有条件的图 G=(V, E)：

顶点集 (Vertices): V = {0, 1, 2} (因为 n=3)。
边集 (Edges): E 包含2条边 (|E|=2)。
图的属性:
无自环 (¬E(X,X))。
无向图 (E(X,Y) ↔ E(Y,X))。
恰好有2个顶点的度数为奇数 (∃_{=2} X: Odd(X))。
Odd(X) 的定义是：顶点X的度数为奇数。

"""
import itertools

def solve_m_odd_n3():
    #  定义命题变量
    # 由于图是无向且无自环的，对于n=3的图，只有3条可能的边。
    # e_01: 顶点0和1之间有边
    # e_02: 顶点0和2之间有边
    # e_12: 顶点1和2之间有边
    possible_edges = ['e_01', 'e_02', 'e_12']
    
    valid_model_count = 0 # 计数有效模型的数量
    valid_models = [] # 存储有效模型的边集


    # 2. 穷举所有可能的图结构
    # 一个图结构由这3条边是否存在来定义。共有 2^3 = 8 种可能性。
    # 我们用 (True, True, False) 代表 e_01=True, e_02=True, e_12=False
    # itertools.product([False, True], repeat=3) 会生成从 (False, False, False) 到 (True, True, True) 的所有8种组合，每一种组合都代表一个唯一的图。
    for edge_values in itertools.product([False, True], repeat=3): 
        model = dict(zip(possible_edges, edge_values))
        
        # 3. 验证约束条件
        
        # 约束 1: 边的数量 |E| 必须等于 2
        num_edges = sum(model.values())
        if num_edges != 2:
            continue  # 不满足边数约束，跳过此模型

        # 约束 2: 恰好有2个顶点的度数为奇数
        
        # 计算每个顶点的度数
        # int(True) = 1, int(False) = 0
        degrees = {
            0: int(model['e_01']) + int(model['e_02']),
            1: int(model['e_01']) + int(model['e_12']),
            2: int(model['e_02']) + int(model['e_12'])
        }
        
        # 统计度数为奇数的顶点数量
        odd_degree_vertex_count = 0
        for vertex in degrees:
            if degrees[vertex] % 2 == 1:
                odd_degree_vertex_count += 1
        
        # 检查奇数度顶点数量是否为2
        if odd_degree_vertex_count == 2:
            # 如果两个约束都满足，这是一个有效的模型
            valid_model_count += 1
            valid_models.append(model)

    # 4. 输出结果
    print(f"求解问题: m-odd-degree-graph (n=3, |E|=2)")
    print("-" * 40)
    print(f"总共检查了 {2**len(possible_edges)} 种可能的图结构。")
    print(f"找到的有效模型数量: {valid_model_count}")
    print("-" * 40)
    
    if valid_models:
        print("有效的模型 (边集) 如下:")
        for i, model in enumerate(valid_models):
            edges = {edge for edge, exists in model.items() if exists}
            print(f"  模型 {i+1}: {edges}")

if __name__ == '__main__':
    solve_m_odd_n3()
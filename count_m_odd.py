import itertools
import time
import csv


def solve_m_odd(n: int, m: int, k: int):
    """
    为一个通用的 k-odd-degree-graph 问题求解模型数量。

    Args:
        n (int): 顶点数量 (domain size)。
        k (int): 图中边的确切数量。
        m (int): 度数为奇数的顶点的确切数量。
    """
    # print(f"求解问题: k-odd-degree-graph (n={n}, |E|={k}, |Odd|={m})")
    # print("-" * 60)
    # start_time = time.time()

    # 1. 根据 n 自动生成所有可能的边
    # 顶点集为 {0, 1, ..., n-1}
    vertices = range(n)
    # 使用 itertools.combinations 确保无自环和无向（如 'e_10' 和 'e_01' 只取其一） 也就是没有重复情况。# 从 vertices 这个可迭代对象（在你的代码中是 range(n)）中，取出所有长度为 2 的、不重复的元素组合。
    all_possible_edges = [f"e_{i}{j}" for i, j in itertools.combinations(
        vertices, 2)]  # ['e_01', 'e_02', 'e_03', 'e_12', 'e_13', 'e_23']。

    # 检查请求的边数是否可能
    if k > len(all_possible_edges):
        print(f"错误: 请求的边数 {k} 大于可能的最大边数 {len(all_possible_edges)}。")
        print("找到的有效模型数量: 0")
        return

    valid_model_count = 0
    valid_models = []

    # 2. 遍历所有正好包含 k 条边的图组合
    # 这比遍历 2^|all_possible_edges| 种可能要高效得多
    # 它返回一个迭代器，该迭代器会逐一产出元组（Tuple）：('e_01', 'e_02', 'e_03')  <- 这是一个图
    graph_iterator = itertools.combinations(all_possible_edges, k)

    total_graphs_to_check = 0
    for i, current_edges in enumerate(graph_iterator):
        total_graphs_to_check = i + 1
        # current_edges 是一个包含 k 条边的元组，代表一个图

        # 3. 验证度数约束
        degrees = {v: 0 for v in vertices}  # 初始化每个顶点的度数为0

        # 计算当前图中每个顶点的度数
        for edge in current_edges:  # ('e_01', 'e_02', 'e_03')
            # 从 'e_ij' 字符串中解析出顶点 i 和 j
            v1, v2 = int(edge[2]), int(edge[3])  # 'e_01' -> v1=0, v2=1 字符串提取
            degrees[v1] += 1
            degrees[v2] += 1

        # 统计度数为奇数的顶点数量
        odd_degree_vertex_count = 0
        for vertex in degrees:
            if degrees[vertex] % 2 == 1:
                odd_degree_vertex_count += 1

        # 检查奇数度顶点数量是否等于 m
        if odd_degree_vertex_count == m:
            valid_model_count += 1
            # 为了节省内存，可以只在需要时记录模型
            # valid_models.append(set(current_edges))

    # end_time = time.time()

    # 4. 输出结果
    # print(f"总共检查了 {total_graphs_to_check} 个恰好有 {k} 条边的图结构。")
    # print(f"找到的有效模型数量: {valid_model_count}")
    # print(f"计算耗时: {end_time - start_time:.4f} 秒")
    # print("-" * 60)

    # 如果需要，可以取消下面的注释来打印找到的模型
    # if valid_models:
    #     print("有效模型的前5个 (边集) 如下:")
    #     for i, model_edges in enumerate(valid_models[:5]):
    #         print(f"  模型 {i+1}: {model_edges}")
    return valid_model_count


if __name__ == '__main__':
    # # 调用新函数，重现 n=3, k=2, m=2 的原始问题
    # solve_m_odd(n=3, k=1, m=2)

    # # 尝试一些其他的参数组合
    # print("\n尝试其他参数组合:")
    # solve_m_odd(n=4, k=1, m=2)
    # solve_m_odd(n=5, k=1, m=2)
    # solve_m_odd(n=6, k=1, m=2)
    output_filename = "/home/sunshixin/pycharm_workspace/WFOMC/experiment/check/check_m_odd/count_m_odd_output.csv"
    with open(output_filename, "w", newline='') as f:
        writer = csv.writer(f)
        # 先确定最大 n
        max_n = 8
        for n in range(1, max_n + 1):
            max_k = n * (n - 1) // 2
            # 写表头
            if n == 1:
                header = ["n", "m"] + [f"k={k}" for k in range(max_k + 1)]
                writer.writerow(header)
            for m in range(0, n + 1, 2):  # m为奇数度顶点数，必须为偶数
                row = [n, m]
                for k in range(max_k + 1):
                    count = solve_m_odd(n=n, m=m, k=k)
                    row.append(count)
                    print(f"n={n}, m={m}, k={k} -> 有效模型数量: {count}")
                writer.writerow(row)
                f.flush()

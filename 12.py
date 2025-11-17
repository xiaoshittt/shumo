import random
from typing import List


class Item:
    def __init__(self, id, weight, volume, material, fragility, category, delivery):
        self.id = id
        self.weight = weight
        self.volume = volume
        self.material = material
        self.fragility = fragility
        self.category = category
        self.delivery = delivery

    def __repr__(self):
        return f"Item({self.id})"


# 完整的商品数据（只在这里出现一次）
items_data = [
    [1, 16.27, 159, 1, 1, 'A', 'T2'], [2, 24.14, 155, 2, 2, 'B', 'T1'],
    [3, 21.32, 192, 1, 1, 'A', 'T2'], [4, 15.97, 128, 3, 3, 'A', 'T1'],
    [5, 17.78, 176, 3, 3, 'C', 'T2'], [6, 20.47, 176, 3, 3, 'C', 'T1'],
    [7, 24.58, 138, 2, 2, 'B', 'T2'], [8, 24.65, 157, 1, 1, 'A', 'T1'],
    [9, 16.57, 107, 1, 1, 'A', 'T2'], [10, 24.71, 105, 2, 2, 'B', 'T1'],
    [11, 24.58, 153, 3, 3, 'C', 'T2'], [12, 19.85, 178, 1, 1, 'A', 'T1'],
    [13, 23.01, 194, 1, 1, 'A', 'T2'], [14, 16.42, 113, 1, 1, 'B', 'T1'],
    [15, 19.22, 157, 2, 2, 'B', 'T2'], [16, 24.16, 147, 3, 3, 'C', 'T1'],
    [17, 22.92, 101, 2, 2, 'B', 'T2'], [18, 24.6, 134, 2, 2, 'A', 'T1'],
    [19, 21.56, 116, 2, 2, 'B', 'T2'], [20, 15.35, 180, 1, 1, 'A', 'T1'],
    [21, 23.49, 131, 3, 3, 'C', 'T2'], [22, 24.34, 153, 1, 1, 'A', 'T1'],
    [23, 21.79, 116, 3, 3, 'C', 'T2'], [24, 22.58, 160, 1, 1, 'A', 'T1'],
    [25, 22.43, 126, 2, 2, 'B', 'T2'], [26, 18.92, 166, 2, 2, 'B', 'T1'],
    [27, 21.56, 169, 3, 3, 'C', 'T2'], [28, 16.71, 175, 1, 1, 'A', 'T1'],
    [29, 22.06, 145, 3, 3, 'C', 'T2'], [30, 15.31, 108, 3, 3, 'C', 'T1'],
    [31, 17.77, 123, 2, 2, 'B', 'T2'], [32, 15.46, 192, 2, 2, 'B', 'T1'],
    [33, 15.97, 115, 2, 2, 'A', 'T2'], [34, 23.24, 183, 1, 1, 'A', 'T1'],
    [35, 21.95, 154, 2, 2, 'B', 'T2'], [36, 18.17, 200, 2, 2, 'B', 'T1'],
    [37, 24.51, 107, 3, 3, 'C', 'T2'], [38, 15.34, 144, 3, 3, 'C', 'T1'],
    [39, 19.39, 110, 2, 2, 'B', 'T2'], [40, 18.81, 197, 2, 2, 'A', 'T1'],
    [41, 22.66, 100, 3, 3, 'C', 'T2'], [42, 22.95, 178, 2, 2, 'B', 'T1'],
    [43, 16.87, 182, 2, 2, 'B', 'T2'], [44, 19.9, 187, 3, 3, 'C', 'T1'],
    [45, 19.46, 108, 3, 3, 'C', 'T2'], [46, 21.46, 140, 2, 2, 'B', 'T1'],
    [47, 22.1, 126, 2, 2, 'A', 'T2'], [48, 22.55, 180, 2, 2, 'B', 'T1'],
    [49, 17.76, 143, 1, 1, 'A', 'T2'], [50, 21.8, 191, 1, 1, 'A', 'T1'],
    [51, 21.55, 118, 2, 2, 'B', 'T2'], [52, 16.62, 126, 1, 1, 'A', 'T1'],
    [53, 16.19, 114, 3, 3, 'C', 'T2'], [54, 19.98, 113, 1, 1, 'A', 'T1'],
    [55, 24.6, 187, 1, 1, 'B', 'T2'], [56, 18.4, 158, 1, 1, 'A', 'T1'],
    [57, 20.85, 155, 1, 1, 'A', 'T2'], [58, 17.24, 114, 2, 2, 'B', 'T1'],
    [59, 22.52, 186, 1, 1, 'A', 'T2'], [60, 17.55, 162, 3, 3, 'C', 'T1'],
    [61, 20.06, 135, 2, 2, 'B', 'T2'], [62, 21.99, 151, 1, 1, 'A', 'T1'],
    [63, 23.91, 140, 3, 3, 'C', 'T2'], [64, 24.6, 107, 3, 3, 'C', 'T1'],
    [65, 20.47, 124, 2, 2, 'B', 'T2'], [66, 16.38, 112, 1, 1, 'A', 'T1'],
    [67, 16.49, 118, 1, 1, 'A', 'T2'], [68, 17.57, 124, 2, 2, 'B', 'T1'],
    [69, 23.41, 142, 2, 2, 'B', 'T2'], [70, 17.54, 105, 1, 1, 'A', 'T1'],
    [71, 23.15, 191, 2, 2, 'B', 'T2'], [72, 17.43, 195, 3, 3, 'C', 'T1'],
    [73, 24.3, 149, 1, 1, 'A', 'T2'], [74, 18.5, 149, 1, 1, 'A', 'T1'],
    [75, 16.96, 134, 1, 1, 'B', 'T2'], [76, 17.51, 190, 1, 1, 'A', 'T1'],
    [77, 21.16, 137, 2, 2, 'B', 'T2'], [78, 19.73, 111, 2, 2, 'A', 'T1'],
    [79, 18.52, 178, 1, 1, 'A', 'T2'], [80, 23.31, 139, 1, 1, 'B', 'T1']
]

items = [Item(*data) for data in items_data]


class SolutionQualityEvaluator:
    """解质量评估器 - 全面评估解的质量"""

    def __init__(self, all_items):
        self.all_items = all_items
        self.theoretical_bounds = self.calculate_theoretical_bounds()

    def calculate_theoretical_bounds(self):
        """计算理论界限，用于评估解的质量"""
        # 计算所有商品的重量统计
        all_weights = [item.weight for item in self.all_items]

        # 最大可能总重量（选择最重的24个商品）
        max_possible_weight = sum(sorted(all_weights, reverse=True)[:24])

        # 最小可能总重量（选择最轻的24个商品）
        min_possible_weight = sum(sorted(all_weights)[:24])

        # 理论最小重量差（理想情况）
        theoretical_min_diff = 0.1  # 实际不可能为0，设一个小的理论值

        return {
            'max_total_weight': max_possible_weight,
            'min_total_weight': min_possible_weight,
            'theoretical_min_diff': theoretical_min_diff
        }

    def evaluate_solution_quality(self, individual):
        """全面评估解的质量"""

        # 1. 基础指标计算
        group_weights = [sum(item.weight for item in group) for group in individual]
        weight_diff = max(group_weights) - min(group_weights)
        total_weight = sum(group_weights)

        # 2. 约束检查
        constraints_violation = 0
        fragility_violations = 0
        material_violations = 0

        for group in individual:
            fragility_3_count = sum(1 for item in group if item.fragility == 3)
            materials_count = len(set(item.material for item in group))

            if fragility_3_count > 2:
                fragility_violations += 1
                constraints_violation += 1
            if materials_count > 2:
                material_violations += 1
                constraints_violation += 1

        # 3. 质量评分计算（0-100分）
        quality_score = self.calculate_quality_score(
            weight_diff, total_weight, constraints_violation
        )

        # 4. 质量等级评定
        quality_grade = self.get_quality_grade(quality_score, constraints_violation)

        # 5. 解的可行性判断
        is_feasible = constraints_violation == 0

        return {
            'quality_score': quality_score,
            'quality_grade': quality_grade,
            'weight_diff': weight_diff,
            'total_weight': total_weight,
            'constraints_violation': constraints_violation,
            'fragility_violations': fragility_violations,
            'material_violations': material_violations,
            'group_weights': group_weights,
            'is_feasible': is_feasible,
            'group_weight_std': self.calculate_std(group_weights)  # 重量标准差
        }

    def calculate_quality_score(self, weight_diff, total_weight, constraints_violation):
        """计算质量评分（0-100分）"""

        # 约束违反惩罚（主要因素）- 一票否决
        if constraints_violation > 0:
            base_score = 40  # 即使违反约束也有基础分
            constraint_penalty = constraints_violation * 15
            return max(0, base_score - constraint_penalty)

        # 可行解的评分
        # 重量差评分（50分）
        max_acceptable_diff = 15  # 最大可接受的重量差
        weight_diff_score = 50 * max(0, 1 - weight_diff / max_acceptable_diff)

        # 总重量评分（50分）
        weight_ratio = total_weight / self.theoretical_bounds['max_total_weight']
        weight_score = 50 * weight_ratio

        # 综合评分
        total_score = weight_diff_score + weight_score

        return min(100, total_score)

    def get_quality_grade(self, quality_score, constraints_violation):
        """根据评分和质量等级"""
        if constraints_violation > 0:
            return "❌ 不可行解"
        elif quality_score >= 90:
            return "🎯 优秀"
        elif quality_score >= 80:
            return "✅ 良好"
        elif quality_score >= 70:
            return "⚠️ 中等"
        elif quality_score >= 60:
            return "🔶 及格"
        else:
            return "❌ 较差"

    def calculate_std(self, numbers):
        """计算标准差"""
        if not numbers:
            return 0
        mean = sum(numbers) / len(numbers)
        variance = sum((x - mean) ** 2 for x in numbers) / len(numbers)
        return variance ** 0.5


class GeneticAlgorithm:
    def __init__(self, items, pop_size=100, generations=200, crossover_rate=0.8,
                 mutation_rate=0.15, selection_rate=0.6):
        self.items = items
        self.pop_size = pop_size
        self.generations = generations
        self.crossover_rate = crossover_rate
        self.mutation_rate = mutation_rate
        self.selection_rate = selection_rate

        # 算法参数
        self.alpha = 1.0  # 首要目标权重
        self.beta = 0.1  # 次要目标权重

        # 解质量评估器
        self.quality_evaluator = SolutionQualityEvaluator(items)

    def create_individual(self):
        """创建个体：随机选择24个商品并分成6组"""
        selected_items = random.sample(self.items, 24)
        random.shuffle(selected_items)

        # 分成6组，每组4个
        groups = [selected_items[i:i + 4] for i in range(0, 24, 4)]
        return groups

    def calculate_fitness(self, individual):
        """计算适应度函数 - 基于质量评分"""
        evaluation = self.quality_evaluator.evaluate_solution_quality(individual)

        # 使用质量评分作为适应度，但给可行解额外奖励
        fitness = evaluation['quality_score']
        if evaluation['is_feasible']:
            fitness += 20  # 可行解额外奖励

        return fitness, evaluation['weight_diff'], evaluation['total_weight'], evaluation['constraints_violation']

    def weighted_random_choice(self, population, fitness_scores):
        """手动实现加权随机选择"""
        min_fitness = min(fitness_scores)
        adjusted_fitness = [f - min_fitness + 1 for f in fitness_scores]

        total_fitness = sum(adjusted_fitness)

        # 创建累积概率分布
        cumulative_probs = []
        current_sum = 0
        for fitness in adjusted_fitness:
            current_sum += fitness / total_fitness
            cumulative_probs.append(current_sum)

        # 选择个体
        selected = []
        for _ in range(int(self.pop_size * self.selection_rate)):
            rand_val = random.random()
            for i, cum_prob in enumerate(cumulative_probs):
                if rand_val <= cum_prob:
                    selected.append(population[i])
                    break

        return selected

    def crossover(self, parent1, parent2):
        """交叉操作：两点交叉"""
        if random.random() > self.crossover_rate:
            return parent1, parent2

        # 展平父母
        flat_parent1 = [item for group in parent1 for item in group]
        flat_parent2 = [item for group in parent2 for item in group]

        # 两点交叉
        point1 = random.randint(1, 22)
        point2 = random.randint(point1 + 1, 23)

        child1 = flat_parent1.copy()
        child2 = flat_parent2.copy()

        # 执行交叉
        child1[point1:point2] = flat_parent2[point1:point2]
        child2[point1:point2] = flat_parent1[point1:point2]

        # 处理重复项
        child1 = self.repair_individual(child1)
        child2 = self.repair_individual(child2)

        # 重新分组
        child1_groups = [child1[i:i + 4] for i in range(0, 24, 4)]
        child2_groups = [child2[i:i + 4] for i in range(0, 24, 4)]

        return child1_groups, child2_groups

    def repair_individual(self, individual):
        """修复个体：处理重复和缺失的商品"""
        item_counts = {}
        for item in individual:
            item_counts[item.id] = item_counts.get(item.id, 0) + 1

        duplicates = [item_id for item_id, count in item_counts.items() if count > 1]
        all_item_ids = [item.id for item in individual]
        missing_items = [item for item in self.items if item.id not in all_item_ids]

        for dup_id in duplicates:
            indices = [i for i, item in enumerate(individual) if item.id == dup_id]
            for idx in indices[1:]:
                if missing_items:
                    individual[idx] = missing_items.pop(0)

        return individual

    def mutation(self, individual):
        """变异操作：随机交换组内商品"""
        if random.random() > self.mutation_rate:
            return individual

        group1_idx, group2_idx = random.sample(range(6), 2)
        group1, group2 = individual[group1_idx], individual[group2_idx]

        item1_idx = random.randint(0, 3)
        item2_idx = random.randint(0, 3)

        group1[item1_idx], group2[item2_idx] = group2[item2_idx], group1[item1_idx]

        return individual

    def calculate_average(self, numbers):
        """计算平均值"""
        return sum(numbers) / len(numbers) if numbers else 0

    def run(self):
        """运行遗传算法"""
        population = [self.create_individual() for _ in range(self.pop_size)]

        best_individual = None
        best_fitness = -float('inf')
        best_evaluation = None
        fitness_history = []
        quality_history = []
        feasible_count_history = []  # 记录每代可行解数量

        print("开始优化...")
        for generation in range(self.generations):
            fitness_scores = []
            quality_scores = []
            feasible_count = 0

            for individual in population:
                fitness, weight_diff, total_weight, penalty = self.calculate_fitness(individual)
                fitness_scores.append(fitness)

                # 评估解质量
                evaluation = self.quality_evaluator.evaluate_solution_quality(individual)
                quality_scores.append(evaluation['quality_score'])

                if evaluation['is_feasible']:
                    feasible_count += 1

                if fitness > best_fitness and evaluation['is_feasible']:
                    best_fitness = fitness
                    best_individual = [group.copy() for group in individual]
                    best_evaluation = evaluation

            # 记录历史
            avg_fitness = self.calculate_average(fitness_scores)
            avg_quality = self.calculate_average(quality_scores)

            fitness_history.append(avg_fitness)
            quality_history.append(avg_quality)
            feasible_count_history.append(feasible_count)

            if generation % 50 == 0:
                print(f"第 {generation:3d} 代: "
                      f"适应度 = {avg_fitness:6.1f}, "
                      f"质量分 = {avg_quality:5.1f}, "
                      f"可行解 = {feasible_count:2d}/{self.pop_size}")

            # 选择
            selected = self.weighted_random_choice(population, fitness_scores)

            # 交叉和变异
            new_population = []
            while len(new_population) < self.pop_size:
                parent1, parent2 = random.sample(selected, 2)
                child1, child2 = self.crossover(parent1, parent2)
                child1 = self.mutation(child1)
                child2 = self.mutation(child2)
                new_population.extend([child1, child2])

            population = new_population[:self.pop_size]

        return best_individual, best_evaluation, fitness_history, quality_history, feasible_count_history


def print_detailed_solution_analysis(individual, evaluation):
    """打印详细的解质量分析"""
    print("\n" + "=" * 80)
    print("🔍 详细解质量分析报告")
    print("=" * 80)

    print(f"\n📊 综合评估:")
    print(f"  质量评分: {evaluation['quality_score']:.1f}/100")
    print(f"  质量等级: {evaluation['quality_grade']}")
    print(f"  可行性: {'✅ 可行解' if evaluation['is_feasible'] else '❌ 不可行解'}")

    print(f"\n🎯 目标函数表现:")
    print(f"  组间重量差: {evaluation['weight_diff']:.2f} (越小越好)")
    print(f"  总重量: {evaluation['total_weight']:.2f} (越大越好)")
    print(f"  重量标准差: {evaluation['group_weight_std']:.2f} (越小越均衡)")

    print(f"\n⚖️ 约束满足情况:")
    print(f"  总约束违反: {evaluation['constraints_violation']} 处")
    print(f"  易碎约束违反: {evaluation['fragility_violations']} 组")
    print(f"  材质约束违反: {evaluation['material_violations']} 组")

    print(f"\n📈 分组重量分布:")
    group_weights = evaluation['group_weights']
    for i, weight in enumerate(group_weights, 1):
        deviation = weight - sum(group_weights) / len(group_weights)
        print(f"  第{i}组: {weight:6.2f} (偏差: {deviation:+.2f})")

    print(f"\n💡 改进建议:")
    if not evaluation['is_feasible']:
        print("  - 优先修复约束违反问题")
    if evaluation['weight_diff'] > 10:
        print("  - 重量均衡性有待提高")
    if evaluation['quality_score'] < 80:
        print("  - 建议重新运行算法或调整参数")


def print_solution(individual, evaluation):
    """打印最优分组方案"""
    print("\n" + "=" * 80)
    print("📦 最优分组方案")
    print("=" * 80)

    material_names = {1: '金属', 2: '塑料', 3: '陶瓷'}
    fragility_names = {1: '不易碎', 2: '中等易碎', 3: '极易碎'}

    for i, group in enumerate(individual, 1):
        group_weight = sum(item.weight for item in group)
        fragility_3_count = sum(1 for item in group if item.fragility == 3)
        materials = set(item.material for item in group)
        material_names_list = [material_names[m] for m in materials]

        print(f"\n第 {i} 组 (总重量: {group_weight:.2f}):")
        print(f"  商品ID: {[item.id for item in group]}")
        print(f"  易碎等级3: {fragility_3_count}/2, 材质种类: {len(materials)}/2 {material_names_list}")

        for item in group:
            material_name = material_names[item.material]
            fragility_name = fragility_names[item.fragility]
            print(f"    - 商品{item.id:2d}: 重量{item.weight:5.2f}, 材质{material_name}, 易碎{fragility_name}")


# 运行算法
if __name__ == "__main__":
    print("开始运行跨境电商商品分组优化算法...")
    print(f"商品总数: {len(items)}")
    print(f"需要选出: 24件商品")
    print(f"分成: 6组，每组4件商品")

    # 创建遗传算法实例
    ga = GeneticAlgorithm(
        items=items,
        pop_size=80,
        generations=150,
        crossover_rate=0.8,
        mutation_rate=0.15,
        selection_rate=0.6
    )

    # 运行算法
    best_individual, best_evaluation, fitness_history, quality_history, feasible_history = ga.run()

    # 输出结果
    if best_individual and best_evaluation:
        # 详细质量分析
        print_detailed_solution_analysis(best_individual, best_evaluation)

        # 分组方案
        print_solution(best_individual, best_evaluation)

        # 优化过程总结
        print(f"\n📊 优化过程总结:")
        print(f"  最终质量分: {quality_history[-1]:.1f}/100")
        print(f"  最终可行解: {feasible_history[-1]}/80")
        print(f"  质量提升: {quality_history[-1] - quality_history[0]:.1f} 分")

        print("\n✅ 问题1求解完成！")
    else:
        print("❌ 未找到满足所有约束的解")

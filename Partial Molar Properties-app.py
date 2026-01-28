import streamlit as st

# --- 页面设置 ---
st.set_page_config(page_title="Ch5-2: 偏摩尔性质", layout="centered")

# --- 侧边栏：老师模式 ---
st.sidebar.title("🔧 调试设置")
unlock_all = st.sidebar.checkbox("我是老师 (一键解锁所有关卡)", value=False)

# --- 初始化状态 ---
if 'level_pmp' not in st.session_state:
    st.session_state.level_pmp = 1 
if 'q_status_pmp' not in st.session_state:
    st.session_state.q_status_pmp = {} 

# --- 核心函数 ---
def create_question(q_id, q_text, options, correct_idx, recall_title, recall_content):
    st.markdown(f"#### Q{q_id}: {q_text}")
    key = f"q_{q_id}_pmp"
    user_choice = st.radio("请选择：", options, key=key, index=None)
    submit = st.button(f"提交 Q{q_id}", key=f"btn_{q_id}_pmp")
    
    is_correct = False
    if submit and user_choice:
        if options.index(user_choice) == correct_idx:
            st.success("✅ 正确！")
            st.session_state.q_status_pmp[q_id] = True
            is_correct = True
        else:
            st.error("❌ 错误")
            st.session_state.q_status_pmp[q_id] = False
            with st.expander(f"💡 {recall_title} (点我补课)", expanded=True):
                st.info(recall_content)
    elif st.session_state.q_status_pmp.get(q_id, False):
        st.success("✅ 已通过")
        is_correct = True
    st.markdown("---")
    return is_correct

# --- 标题区 ---
st.title("🧪 第五章 第2节：偏摩尔性质")
st.write("在混合物中，**1 + 1 $\\neq$ 2**。为什么？因为分子之间会“打架”或者“抱团”。")
st.info("🎯 **任务**：理解偏摩尔性质的物理意义，掌握加和公式与 Gibbs-Duhem 方程。")

# ==========================================
# 关卡 1：概念轰炸 (Concept & Definition) - 4题
# ==========================================
st.header("第一关：打破直觉 (Concept) 🔨")
st.caption("这一关有4道题，专门用来纠正我们对混合物的错误直觉。")

# Q1: 宏观现象
q1_ok = create_question(
    q_id=1,
    q_text="将 50mL 的乙醇和 50mL 的水混合，最终的总体积 V_total 会是？",
    options=[
        "等于 100mL (体积是可加的)",
        "小于 100mL (发生体积收缩)",
        "大于 100mL (发生体积膨胀)",
        "不确定"
    ],
    correct_idx=1,
    recall_title="1+1 < 2",
    recall_content="**分子间作用力变了**\n\n"
                   "水和乙醇分子之间形成了氢键，分子排布更紧密了。\n"
                   "所以，混合物的总体积**不等于**各组分纯体积之和。\n"
                   "这就是为什么要引入“偏摩尔体积”——我们需要一个新量来描述乙醇在水里的真实贡献。"
)

# Q2: 数学定义
q2_ok = create_question(
    q_id=2,
    q_text="偏摩尔性质 $\\bar{M}_i$ 的严格数学定义是：",
    options=[
        "∂(nM) / ∂T",
        "∂(nM) / ∂P",
        "[ ∂(nM) / ∂ni ] 在恒 T, P, nj 下",
        "[ ∂M / ∂ni ] 在恒 T, P, nj 下"
    ],
    correct_idx=2,
    recall_title="对总量的偏导",
    recall_content="**公式要背牢**\n\n"
                   "$\\bar{M}_i = [\\frac{\\partial (nM)}{\\partial n_i}]_{T, P, n_{j \\neq i}}$\n"
                   "注意两点：\n"
                   "1. 被微的是**广度性质总量** $(nM)$，不是摩尔性质 $M$。\n"
                   "2. 必须恒定 **T, P** 和其他组分摩尔数 $n_j$。"
)

# Q3: 强度还是广度？
q3_ok = create_question(
    q_id=3,
    q_text="偏摩尔性质 $\\bar{M}_i$ 本身属于哪种性质？",
    options=[
        "广度性质 (Extensive)，与物质总量成正比",
        "强度性质 (Intensive)，与物质总量无关，只取决于T, P, 组成",
        "既不是强度也不是广度",
        "取决于具体的 M 是什么"
    ],
    correct_idx=1,
    recall_title="它像密度一样",
    recall_content="**偏摩尔量是强度性质**\n\n"
                   "虽然它定义里有 $nM$ (广度)，但它是一个变化率（斜率）。\n"
                   "这就好比：\n"
                   "- 质量(m) 是广度。\n"
                   "- 体积(V) 是广度。\n"
                   "- 密度 $\\rho = m/V$ 是强度。\n"
                   "同样，$\\bar{V}_i$ 是每增加 1mol 物质带来的体积变化，它只和当前的**浓度**有关，和桶里有多少水无关。"
)

# Q4: 物理意义
q4_ok = create_question(
    q_id=4,
    q_text="在无限稀溶液中，溶质的偏摩尔体积 $\\bar{V}_i^\\infty$ 可以是负值吗？",
    options=[
        "不可能，体积怎么可能是负的",
        "可能，这意味着加入溶质后，溶液总体积反而减小了",
        "不可能，最少是 0",
        "只在高温高压下可能"
    ],
    correct_idx=1,
    recall_title="破坏者",
    recall_content="**贡献可以是负的**\n\n"
                   "偏摩尔体积不是该分子“自身的大小”，而是它对“总体积的贡献”。\n"
                   "比如硫酸镁溶于水（电致伸缩效应），水分子被紧紧吸附在离子周围。\n"
                   "你加了一点盐，结果水收缩的体积比盐本身的体积还大，总体积反而减小了！\n"
                   "这时，溶质的偏摩尔体积就是**负值**。"
    )

# --- 判定 1 ---
if (q1_ok and q2_ok and q3_ok and q4_ok) or unlock_all:
    if st.session_state.level_pmp < 2:
        st.session_state.level_pmp = 2
    st.success("🎉 第一关通关！看来你已经接受了“热力学反直觉”的设定。")
else:
    st.warning("🔒 下一关已锁定。")

# ==========================================
# 关卡 2：加和性 (Summability)
# ==========================================
if st.session_state.level_pmp >= 2 or unlock_all:
    st.header("第二关：重新构建整体 🏗️")
    st.caption("既然 1+1 不等于 2，那总性质到底等于什么？")

    # Q5: 集合公式
    st.markdown(r"$$ (nM) = \sum n_i \times \underline{\quad?\quad} $$")
    q5_ok = create_question(
        q_id=5,
        q_text="对于混合物体系，总广度性质 $(nM)$ 等于各组分摩尔数乘以什么？",
        options=[
            "纯组分摩尔性质 M_i",
            "偏摩尔性质 bar_M_i",
            "偏摩尔性质的变化量 Δbar_M_i",
            "理想气体摩尔性质 M_ig"
        ],
        correct_idx=1,
        recall_title="欧拉定理",
        recall_content="**这是偏摩尔性质存在的意义**\n\n"
                   "公式：$V_{total} = n_1 \\bar{V}_1 + n_2 \\bar{V}_2 + ...$\n"
                   "虽然我们不能用纯体积 $V_1$ 相加，但如果我们知道了它们在混合状态下的“有效体积”（即偏摩尔体积 $\\bar{V}_1$），就可以直接线性相加了。\n"
                   "这就是著名的 **Summability Relation (集合公式)**。"
    )

    # Q6: 纯组分的极限
    q6_ok = create_question(
        q_id=6,
        q_text="当混合物中组分 $i$ 的摩尔分数 $x_i \\rightarrow 1$ （即变成纯物质）时，其偏摩尔性质 $\\bar{M}_i$ 趋近于什么？",
        options=[
            "0",
            "无穷大",
            "纯组分摩尔性质 M_i",
            "无法确定"
        ],
        correct_idx=2,
        recall_title="回归本真",
        recall_content="**纯物质是混合物的特例**\n\n"
                   "当你周围都是你自己的同类时，你就没有“混合效应”了。\n"
                   "此时，偏摩尔性质 = 纯组分摩尔性质。\n"
                   "$\\lim_{x_i \\to 1} \\bar{M}_i = M_i$"
    )

    if (q5_ok and q6_ok) or unlock_all:
        if st.session_state.level_pmp < 3:
            st.session_state.level_pmp = 3
        st.success("🎉 第二关通关！你会算总账了。")
    else:
        st.warning("🔒 最终关已锁定。")

# ==========================================
# 关卡 3：Gibbs-Duhem 方程 (The Constraint)
# ==========================================
if st.session_state.level_pmp >= 3 or unlock_all:
    st.header("第三关：跷跷板效应 ⚖️")
    st.caption("在一个体系里，各组分的偏摩尔性质不是独立的，它们互相制约。")

    # Q7: 互相牵制
    q7_ok = create_question(
        q_id=7,
        q_text="对于二元体系，在恒温恒压下，如果组分 1 的偏摩尔体积 $\\bar{V}_1$ 随浓度增加而**增大**，那么组分 2 的偏摩尔体积 $\\bar{V}_2$ 必须：",
        options=[
            "也增大",
            "保持不变",
            "减小",
            "可以是任意值"
        ],
        correct_idx=2,
        recall_title="Gibbs-Duhem 方程",
        recall_content="**此消彼长**\n\n"
                   "公式：$\\sum x_i d\\bar{M}_i = 0$ (恒T, P)\n"
                   "对于二元系：$x_1 d\\bar{V}_1 + x_2 d\\bar{V}_2 = 0$\n"
                   "这意味着 $d\\bar{V}_1$ 和 $d\\bar{V}_2$ 必须**异号**。\n"
                   "想象一个跷跷板，一边高了，另一边必须低，以保持系统的平衡。"
    )

    # Q8: 实际应用
    q8_ok = create_question(
        q_id=8,
        q_text="Gibbs-Duhem 方程在化工热力学中最常用的用途是？",
        options=[
            "计算反应热",
            "检验实验测得的气液平衡(VLE)数据是否自洽/准确",
            "计算临界点",
            "设计换热器"
        ],
        correct_idx=1,
        recall_title="热力学测谎仪",
        recall_content="**数据一致性检验**\n\n"
                   "因为 $\\bar{M}_i$ 之间有严格的数学约束。\n"
                   "如果我们实验测出了两个组分的活度系数（属于偏摩尔性质的一种），我们可以把它们代入 Gibbs-Duhem 方程。\n"
                   "如果方程不成立（左边不等于0），说明实验数据**是错的**。"
    )

    if (q7_ok and q8_ok) or unlock_all:
        st.success("🏆 全通关！\n\n"
                   "这一节你掌握了处理混合物的核心思想：\n"
                   "1. 混合不是简单加和。\n"
                   "2. 用偏摩尔性质($\\bar{M}_i$)代替纯性质($M_i$)就能加和了。\n"
                   "3. 组分之间通过 Gibbs-Duhem 方程互相牵制。")

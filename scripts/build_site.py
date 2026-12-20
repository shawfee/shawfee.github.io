#!/usr/bin/env python3
"""生成中英双语个人学术主页：中文 index.html（根目录）+ 英文 en/index.html。

所有内容集中在下面的数据表里，改一处两页同步；运行本脚本即可重新生成两页 HTML。
"""
import html
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape

# ---------------------------------------------------------------- 数据

PAPERS = [
    # (中文题名, 英文题名, 中文刊名, 英文刊名, 年卷期页)
    ("企业家精神与新质生产力", "Entrepreneurship and New Quality Productive Forces",
     "软科学", "Soft Science", "2026(6)"),
    ("宏观审慎工具与银行系统性风险", "Macroprudential Tools and Bank Systemic Risk",
     "国际金融研究", "Studies of International Finance", "2023(2): 37–46"),
    ("金融衍生品持有与银行风险承担：“风险管理”抑或“利益驱动”？",
     "Financial Derivatives Holding and Bank Risk-Taking: “Risk Management” or “Profit-Driven”?",
     "会计与经济研究", "Accounting and Economics Research", "2022, 36(5): 105–126"),
    ("Firm life cycle and debt maturity structure: evidence from China",
     "Firm life cycle and debt maturity structure: evidence from China",
     "Accounting & Finance", "Accounting & Finance", "2021, 61(1): 937–976"),
    ("金融衍生工具与银行系统性风险", "Financial Derivatives and Bank Systemic Risk",
     "国际金融研究", "Studies of International Finance", "2020(1): 76–85"),
    ("卖空压力下资产误定价与企业资本投资研究",
     "Asset Mispricing and Corporate Capital Investment under Short-Selling Pressure",
     "经济经纬", "Economic Survey", "2019(6): 141–148"),
    ("资产误定价、机构投资者与股价崩盘风险",
     "Asset Mispricing, Institutional Investors and Stock Price Crash Risk",
     "经济经纬", "Economic Survey", "2018(2): 143–150"),
    ("信息型市场操纵行为研究进展", "Research Progress on Information-Based Market Manipulation",
     "经济学动态", "Economic Perspectives", "2018(7): 130–140"),
    ("机构投资者与公司综合信息透明度",
     "Institutional Investors and Corporate Comprehensive Information Transparency",
     "财务研究", "Financial Research", "2016(5): 77–87"),
    ("会计准则国际趋同提高了会计信息透明度吗?——基于AH股公司的经验分析",
     "Does IFRS Convergence Improve Accounting Information Transparency? Evidence from A+H Share Companies",
     "经济经纬", "Economic Survey", "2014(5): 115–120"),
    ("产权保护、公共领域与会计制度变迁",
     "Property Rights Protection, the Public Domain and the Evolution of Accounting Institutions",
     "会计研究", "Accounting Research", "2013(6): 26–32"),
    ("基于方法修正视角的股市信息透明度与市场波动性",
     "Stock Market Information Transparency and Market Volatility: A Methodological Correction Perspective",
     "软科学", "Soft Science", "2013(6): 20–24"),
    ("股票市场透明度对价格发现效率的影响——基于开盘竞价方式转变的事件研究",
     "The Impact of Stock Market Transparency on Price Discovery Efficiency: "
     "An Event Study of the Opening Call Auction Reform",
     "系统工程理论与实践", "Systems Engineering — Theory & Practice", "2013(5): 1089–1098"),
    ("股票市场收盘集合竞价对市场有效性的影响——来自深圳证券交易所的证据",
     "The Impact of Closing Call Auctions on Market Efficiency: Evidence from the Shenzhen Stock Exchange",
     "经济经纬", "Economic Survey", "2012(5): 152–156"),
    ("股市透明度与价格发现效率:指令不平衡驱动视角",
     "Market Transparency and Price Discovery Efficiency: An Order Imbalance Perspective",
     "南方经济", "South China Journal of Economics", "2012(12): 56–68"),
    ("开盘集合竞价透明度与价格发现效率",
     "Opening Call Auction Transparency and Price Discovery Efficiency",
     "上海经济研究", "Shanghai Journal of Economics", "2012(11): 45–54"),
    ("股票市场透明度、信息份额与价格发现效率",
     "Stock Market Transparency, Information Shares and Price Discovery Efficiency",
     "中国管理科学", "Chinese Journal of Management Science", "2012(3): 10–19"),
    ("企业产权、管理者背景特征与投资效率",
     "Corporate Ownership, Managerial Background Characteristics and Investment Efficiency",
     "管理世界", "Management World", "2011(1): 135–144"),
]

BOOKS = [
    ("张肖飞. 公司综合信息透明度的经济效果研究. 北京: 中国财政经济出版社, 2019.",
     "Xiaofei Zhang. A Study on the Economic Consequences of Corporate Comprehensive "
     "Information Transparency. Beijing: China Financial &amp; Economic Publishing House, 2019."),
    ("张肖飞. 资产误定价与系统性金融风险平滑性释放研究. 北京: 中国财政经济出版社, 2020.",
     "Xiaofei Zhang. Asset Mispricing and the Smooth Release of Systemic Financial Risk. "
     "Beijing: China Financial &amp; Economic Publishing House, 2020."),
    ("张肖飞. 上市公司非经常性损益的信息噪音研究. 北京: 经济科学出版社, 2014.",
     "Xiaofei Zhang. Information Noise in Non-Recurring Gains and Losses of Listed Companies. "
     "Beijing: Economic Science Press, 2014."),
    ("张肖飞. 证券市场透明度与价格发现效率关系研究. 北京: 经济科学出版社, 2013.",
     "Xiaofei Zhang. Transparency and Price Discovery Efficiency in Securities Markets. "
     "Beijing: Economic Science Press, 2013."),
    ("谢香兵, 张肖飞. 高级财务管理（第2版）. 北京: 经济科学出版社, 2019.（河南省“十四五”规划教材）",
     "Xiangbing Xie, Xiaofei Zhang. Advanced Financial Management (2nd ed.). "
     "Beijing: Economic Science Press, 2019. (Henan Province “14th Five-Year Plan” Textbook)"),
    ("谢香兵, 张肖飞. 财务分析与公司估值. 北京: 经济科学出版社, 2021.",
     "Xiangbing Xie, Xiaofei Zhang. Financial Analysis and Corporate Valuation. "
     "Beijing: Economic Science Press, 2021."),
    ("张肖飞, 冯新扬, 林友谅. 大数据与财务决策. 北京: 清华大学出版社, 2023."
     "（财务管理国家一流专业建设点系列教材）",
     "Xiaofei Zhang, Xinyang Feng, Youliang Lin. Big Data and Financial Decision-Making. "
     "Beijing: Tsinghua University Press, 2023. "
     "(Textbook Series for the National First-Class Undergraduate Program in Financial Management)"),
]

# (中文题名, 英文题名, 中文来源, 英文来源, 编号, 状态 done/ongoing)
RESEARCH_GRANTS = [
    ("资产误定价与系统性金融风险平滑性释放及动态监管研究",
     "Asset Mispricing and the Smooth Release of Systemic Financial Risk and Dynamic Regulation",
     "国家社会科学基金项目", "National Social Science Fund of China", "16BGL050", "done"),
    ("系统性金融风险的内在成因、演化范式及动态监管研究",
     "Intrinsic Causes, Evolutionary Patterns and Dynamic Regulation of Systemic Financial Risk",
     "中国博士后科学基金特别资助项目", "China Postdoctoral Science Foundation (Special Funding)",
     "2017T100289", "done"),
    ("CEO行为偏差对资源配置效率的影响",
     "The Impact of CEO Behavioral Biases on Resource Allocation Efficiency",
     "中国博士后科学基金项目", "China Postdoctoral Science Foundation", "2017M611516", "done"),
    ("股票市场信息透明度、市场质量与信息不对称性研究",
     "Stock Market Information Transparency, Market Quality and Information Asymmetry",
     "国家自然科学基金青年科学基金项目", "National Natural Science Foundation of China (Youth Program)",
     "71101044", "done"),
    ("噪声交易及动因与价格发现效率：影响路径及作用机理研究",
     "Noise Trading and Its Motivations, and Price Discovery Efficiency: Influence Paths and Mechanisms",
     "教育部人文社会科学研究规划基金项目",
     "Humanities and Social Sciences Planning Fund, Ministry of Education", "15YJA790086", "done"),
    ("股票市场透明度对市场质量影响的研究",
     "The Impact of Stock Market Transparency on Market Quality",
     "教育部人文社会科学研究青年基金项目",
     "Humanities and Social Sciences Youth Fund, Ministry of Education", "11YJC790288", "done"),
    ("政府会计制度下事业单位成本核算与管理研究——以科学事业单位为例",
     "Cost Accounting and Management in Public Institutions under the Government Accounting System: "
     "A Case Study of Scientific Institutions",
     "河南省科技厅软科学研究项目",
     "Soft Science Research Program, Department of Science and Technology of Henan Province",
     "222400410615", "done"),
    ("企业生命周期视角下的公司零杠杆策略的动机与后果研究",
     "Motivations and Consequences of Zero-Leverage Strategy: A Corporate Life-Cycle Perspective",
     "河南省科技厅软科学研究项目",
     "Soft Science Research Program, Department of Science and Technology of Henan Province",
     "202400410376", "done"),
    ("新常态下公司治理有效性与市场流动性关系研究",
     "Corporate Governance Effectiveness and Market Liquidity under the New Normal",
     "河南省科技厅软科学研究计划项目",
     "Soft Science Research Program, Department of Science and Technology of Henan Province",
     "172400410650", "done"),
    ("河南省企业财务决策与管理者的非理性行为研究",
     "Corporate Financial Decisions and Managers' Irrational Behavior in Henan Province",
     "河南省科技厅软科学研究计划项目",
     "Soft Science Research Program, Department of Science and Technology of Henan Province",
     "132400411079", "done"),
    ("黄河流域生态环境治理信息披露与企业高质量发展研究",
     "Environmental Governance Information Disclosure in the Yellow River Basin "
     "and High-Quality Corporate Development",
     "河南省哲学社会科学规划项目", "Philosophy and Social Science Planning Program of Henan Province",
     "2020BJJ007", "done"),
    ("数字经济下资本市场财务与会计研究",
     "Finance and Accounting in Capital Markets in the Digital Economy",
     "河南省高等学校哲学社会科学创新团队",
     "Innovation Team of Philosophy and Social Sciences, Higher Education Institutions of Henan Province",
     "", "ongoing"),
]

# (中文成果, 英文成果)
RESEARCH_AWARDS = [
    ("2026年，论文“企业家精神对新质生产力的影响研究”获郑州市哲学社会科学优秀成果二等奖。",
     "2026 — Second Prize, Outstanding Achievement Award in Philosophy and Social Sciences "
     "of Zhengzhou City, for “The Impact of Entrepreneurship on New Quality Productive "
     "Forces”."),
    ("2024年，论文“宏观审慎工具与系统性金融风险研究”获河南省高等学校哲学社会科学优秀研究成果奖一等奖。",
     "2024 — First Prize, Outstanding Research Achievement Award in Philosophy and Social "
     "Sciences of Higher Education Institutions of Henan Province, for “Macroprudential "
     "Tools and Systemic Financial Risk”."),
    ("2022年，河南推动沿黄城市高质量发展的对策研究获河南省社会科学界联合会调研课题优秀调研成果一等奖。",
     "2022 — First Prize, Outstanding Research Achievement of Survey Projects, Henan "
     "Provincial Federation of Social Sciences, for “Countermeasures for Promoting "
     "High-Quality Development of Cities along the Yellow River in Henan”."),
    ("2022年，论文“资产误定价、机构投资者与股价崩盘风险”获河南省教育厅优秀科技论文奖一等奖。",
     "2022 — First Prize, Outstanding Science and Technology Paper Award of the Henan "
     "Provincial Department of Education, for “Asset Mispricing, Institutional Investors "
     "and Stock Price Crash Risk”."),
    ("2021年，论文“金融衍生工具与银行系统性风险”获河南省高等学校哲学社会科学优秀研究成果奖特等奖。",
     "2021 — Special Prize, Outstanding Research Achievement Award in Philosophy and Social "
     "Sciences of Higher Education Institutions of Henan Province, for “Financial Derivatives "
     "and Bank Systemic Risk”."),
    ("2015年，论文“两大法系会计法律制度：架构、特征与适应性效率”获2014年度中国会计学会优秀论文三等奖。",
     "2015 — Third Prize, 2014 Outstanding Paper Award of the Accounting Society of China, "
     "for “Accounting Legal Systems of the Two Major Legal Traditions: Structure, "
     "Characteristics and Adaptive Efficiency”."),
    ("2014年，论文“产权保护、公共领域与会计制度变迁”获2013年度中国会计学会优秀论文三等奖。",
     "2014 — Third Prize, 2013 Outstanding Paper Award of the Accounting Society of China, "
     "for “Property Rights Protection, the Public Domain and the Evolution of Accounting "
     "Institutions”."),
]

TEACHING_GRANTS = [
    ("会计专业学位研究生（MPAcc）教育综合改革研究",
     "Comprehensive Reform of Accounting Professional Degree (MPAcc) Education",
     "河南省研究生教育教学改革研究与实践项目",
     "Henan Graduate Education Teaching Reform Research and Practice Project",
     "2017SJGLX115Y", "done"),
    ("专业学位研究生精品教学案例建设（河南省研究生教育改革与质量提升工程项目）",
     "Exemplary Teaching Cases for Professional Degree Graduate Education "
     "(Henan Graduate Education Reform and Quality Improvement Project)",
     "河南省专业学位研究生精品教学案例项目",
     "Henan Graduate Education Reform and Quality Improvement Project",
     "YJS2022AL135", "done"),
    ("数字化背景下新形态教材和资源建设研究与实践——以《大数据与财务决策》为例",
     "Research and Practice on New-Form Textbooks and Resources in the Digital Context: "
     "The Case of Big Data and Financial Decision-Making",
     "河南省高等教育教学改革研究与实践项目",
     "Henan Higher Education Teaching Reform Research and Practice Project",
     "2021SJGLX427", "done"),
    ("人工智能赋能高校教师教学学术能力的机理与路径研究",
     "Mechanisms and Paths for AI-Empowered Teaching Scholarship of University Faculty",
     "河南省教育科学规划重点课题", "Key Project, Henan Education Science Planning",
     "2026JKZD26", "ongoing"),
    ("人工智能赋能研究生培养高质量发展研究与实践",
     "AI-Empowered High-Quality Graduate Education: Research and Practice",
     "河南省高等教育教学改革研究与实践项目（研究生教育类）",
     "Henan Higher Education Teaching Reform Research and Practice Project (Graduate Education)",
     "2025SJGLX311Y", "ongoing"),
    ("河南省研究生教育改革与质量提升工程项目",
     "Henan Graduate Education Reform and Quality Improvement Project",
     "河南省研究生教育改革与质量提升工程项目",
     "Henan Graduate Education Reform and Quality Improvement Project",
     "YJS2026AL138", "ongoing"),
]

TEACHING_ACHIEVEMENTS = [
    ("2021年，河南省一流本科课程《高级财务管理》课程负责人，同时为河南省一流本科课程、"
     "河南省精品在线开放课程《财务管理学》骨干成员。",
     "2021 — Course leader of Advanced Financial Management, a Henan Provincial First-Class "
     "Undergraduate Course; core member of Financial Management, a Henan Provincial First-Class "
     "Undergraduate Course and Henan Provincial Quality Online Open Course."),
    ("2021年，教学成果“会计硕士教学案例库的建设与应用研究”获河南省高等教育教学成果奖"
     "（学位与研究生教育）一等奖，排名第四。",
     "2021 — “Construction and Application of a Teaching Case Library for MPAcc” received the "
     "First Prize of the Henan Provincial Higher Education Teaching Achievement Award "
     "(Degree and Graduate Education), ranked fourth."),
    ("2021年，主讲《财务报表分析与估值》课程获河南省第三届本科高校教师课堂教学创新大赛"
     "（教授组）二等奖。",
     "2021 — Second Prize (Professor Group), the 3rd Henan Provincial Teaching Innovation "
     "Competition for Undergraduate University Teachers, for Financial Statement Analysis "
     "and Valuation."),
    ("2020年，主讲《Corporate Finance》课程获河南省本科教育线上教学优秀课程二等奖。",
     "2020 — Second Prize, Henan Provincial Outstanding Online Course in Undergraduate "
     "Education, for Corporate Finance."),
    ("2018—2020年，撰写的《业绩与股价之谜？——从涪陵榨菜商业模式说起》《房地产企业“花式融资”"
     "策略研究——以华夏幸福为例》等四篇教学案例入选中国专业学位教学案例中心案例库。",
     "2018–2020 — Four teaching cases, including “The Puzzle of Performance and Stock Price: "
     "Starting from the Business Model of Fuling Zhacai” and “A Study of ‘Fancy Financing’ "
     "Strategies of Real Estate Firms: The Case of China Fortune Land Development”, were "
     "selected into the Case Library of the China Professional Degree Teaching Case Center."),
    ("2022年，校级教学研究与实践项目“课程体系与教学《财务管理》内容整体优化的研究与实践”"
     "获校级优秀教学成果奖一等奖。",
     "2022 — First Prize of the University Outstanding Teaching Achievement Award for the "
     "university-level teaching reform project “Research and Practice on the Overall "
     "Optimization of the Curriculum System and the Content of Financial Management”."),
]

UNDERGRAD_COURSES_ZH = ["财务管理", "高级财务管理", "财务报表分析与估值",
                        "Corporate Finance（CPA-Canada）", "Financial Management",
                        "Advanced Financial Management（ACCA）"]
GRAD_COURSES_ZH = ["财务报表与企业经营分析", "会计研究中的Stata应用", "财务管理（MBA）"]
UNDERGRAD_COURSES_EN = ["Financial Management", "Advanced Financial Management",
                        "Financial Statement Analysis and Valuation",
                        "Corporate Finance (CPA-Canada)", "Financial Management",
                        "Advanced Financial Management (ACCA)"]
GRAD_COURSES_EN = ["Financial Statements and Business Analysis",
                   "Applied Stata in Accounting Research", "Financial Management (MBA)"]

# ---------------------------------------------------------------- 文本

ZH = {
    "html_lang": "zh-CN",
    "title": "张肖飞 · 河南财经政法大学会计学院",
    "desc": "张肖飞，河南财经政法大学会计学院教授、博士生导师。研究方向：数字经济下资本市场财务与会计、"
            "公司金融、风险管理、信息披露与资产定价。",
    "skip": "跳到主要内容",
    "name": "张肖飞",
    "role": "教授、博士生导师 · 河南财经政法大学会计学院",
    "meta": "博士（后）｜美国内华达大学里诺分校、爱尔兰卡罗理工学院访问学者",
    "switch_href": "en/", "switch_label": "English", "switch_lang": "en",
    "css": "assets/css/style.css", "icon": "assets/favicon.svg",
    "canonical": "https://shawfee.github.io/",
    "alt_en": "https://shawfee.github.io/en/", "alt_zh": "https://shawfee.github.io/",
    "nav_label": "页面导航",
    "nav": [("about", "简介"), ("research", "研究方向"), ("pubs", "代表性论文"),
            ("books", "著作与教材"), ("grants", "科研项目"), ("awards", "科研获奖"),
            ("teaching", "教学与教研"), ("contact", "联系方式")],
    "h_about": "简介",
    "about": "张肖飞，博士（后），河南财经政法大学会计学院教授、博士生导师。曾在美国内华达大学里诺分校"
             "（University of Nevada, Reno）与爱尔兰卡罗理工学院（Institute of Technology, Carlow）"
             "访问学习。主要研究领域为数字经济下资本市场财务与会计、公司金融、风险管理、信息披露与资产定价。",
    "h_research": "研究方向",
    "research": ["数字经济下资本市场财务与会计", "公司金融", "风险管理", "信息披露与资产定价"],
    "h_pubs": "代表性论文",
    "h_books": "著作与教材",
    "h_grants": "科研项目",
    "h_awards": "科研获奖",
    "h_teaching": "教学与教研",
    "h_contact": "联系方式",
    "h_ug": "本科生课程", "h_pg": "研究生课程",
    "h_tgrants": "教研项目", "h_tach": "教研成果",
    "status_done": "已结项", "status_ongoing": "在研",
    "label_email": "邮箱", "label_github": "GitHub", "label_gitee": "Gitee",
    "footer1": "© 2026 张肖飞 · 河南财经政法大学会计学院",
    "footer2": "更新于 2026 年 12 月",
}

EN = {
    "html_lang": "en",
    "title": "Xiaofei Zhang · Henan University of Economics and Law",
    "desc": "Xiaofei Zhang, Professor and doctoral supervisor at the School of Accounting, "
            "Henan University of Economics and Law. Research: finance and accounting in capital "
            "markets in the digital economy, corporate finance, risk management, information "
            "disclosure and asset pricing.",
    "skip": "Skip to main content",
    "name": "Xiaofei Zhang",
    "role": "Professor and Doctoral Supervisor · School of Accounting, "
            "Henan University of Economics and Law",
    "meta": "PhD | Visiting Scholar, University of Nevada, Reno &amp; Institute of Technology, Carlow",
    "switch_href": "../", "switch_label": "中文", "switch_lang": "zh-CN",
    "css": "../assets/css/style.css", "icon": "../assets/favicon.svg",
    "canonical": "https://shawfee.github.io/en/",
    "alt_en": "https://shawfee.github.io/en/", "alt_zh": "https://shawfee.github.io/",
    "nav_label": "Page navigation",
    "nav": [("about", "About"), ("research", "Research"), ("pubs", "Publications"),
            ("books", "Books"), ("grants", "Grants"), ("awards", "Awards"),
            ("teaching", "Teaching"), ("contact", "Contact")],
    "h_about": "About",
    "about": "Xiaofei Zhang (PhD) is a Professor and doctoral supervisor at the School of "
             "Accounting, Henan University of Economics and Law. He has been a visiting scholar at "
             "the University of Nevada, Reno (USA) and the Institute of Technology, Carlow "
             "(Ireland). His research focuses on finance and accounting in capital markets in the "
             "digital economy, corporate finance, risk management, information disclosure and "
             "asset pricing.",
    "h_research": "Research Interests",
    "research": ["Finance and Accounting in Capital Markets in the Digital Economy",
                 "Corporate Finance", "Risk Management",
                 "Information Disclosure and Asset Pricing"],
    "h_pubs": "Selected Publications",
    "h_books": "Books & Textbooks",
    "h_grants": "Research Grants",
    "h_awards": "Research Awards",
    "h_teaching": "Teaching & Teaching Reform",
    "h_contact": "Contact",
    "h_ug": "Undergraduate Courses", "h_pg": "Graduate Courses",
    "h_tgrants": "Teaching Reform Projects", "h_tach": "Teaching Achievements",
    "status_done": "Completed", "status_ongoing": "Ongoing",
    "label_email": "Email", "label_github": "GitHub", "label_gitee": "Gitee",
    "footer1": "© 2026 Xiaofei Zhang · School of Accounting, "
               "Henan University of Economics and Law",
    "footer2": "Last updated: December 2026",
}


# ---------------------------------------------------------------- 渲染

def render_pubs(lang):
    out = ['<ol class="pubs">']
    for zh_t, en_t, zh_j, en_j, loc in PAPERS:
        t, j = (zh_t, zh_j) if lang == "zh" else (en_t, en_j)
        dot = "" if t.rstrip()[-1] in "?？!！" else "."
        out.append(
            f'<li><span class="pub-title">{E(t)}</span>{dot} '
            f'<span class="venue"><span class="j">{E(j)}</span>, {E(loc)}.</span></li>'
        )
    out.append("</ol>")
    if lang == "en":
        out.append('<p class="note">English titles of Chinese-language publications are '
                   'translations provided for reference.</p>')
    return "\n".join(out)


def render_books(lang):
    idx = 0 if lang == "zh" else 1
    items = "\n".join(f"<li>{b[idx]}</li>" for b in BOOKS)
    return f'<ol class="pubs">\n{items}\n</ol>'


def render_grants(lang, items, T):
    out = ['<ul class="plain">']
    for zh_t, en_t, zh_f, en_f, no, status in items:
        t, f = (zh_t, zh_f) if lang == "zh" else (en_t, en_f)
        label = T["status_done"] if status == "done" else T["status_ongoing"]
        cls = "badge" if status == "done" else "badge ongoing"
        no_part = f", No. {E(no)}" if no and lang == "en" else (f"，编号 {E(no)}" if no else "")
        out.append(
            f'<li><span class="item-title">{E(t)}</span>'
            f'<span class="meta-line">{E(f)}{no_part} '
            f'<span class="{cls}">{label}</span></span></li>'
        )
    out.append("</ul>")
    return "\n".join(out)


def render_achievements(lang, items):
    idx = 0 if lang == "zh" else 1
    lis = "\n".join(f"<li>{E(a[idx])}</li>" for a in items)
    return f'<ul class="plain">\n{lis}\n</ul>'


def render_courses(lang, T):
    ug = UNDERGRAD_COURSES_ZH if lang == "zh" else UNDERGRAD_COURSES_EN
    pg = GRAD_COURSES_ZH if lang == "zh" else GRAD_COURSES_EN
    sep = "、" if lang == "zh" else ", "
    return (
        f'<p class="course-row"><strong>{T["h_ug"]}：</strong>{E(sep.join(ug))}</p>'
        if lang == "zh" else
        f'<p class="course-row"><strong>{T["h_ug"]}:</strong> {E(sep.join(ug))}</p>'
    ), (
        f'<p class="course-row"><strong>{T["h_pg"]}：</strong>{E(sep.join(pg))}</p>'
        if lang == "zh" else
        f'<p class="course-row"><strong>{T["h_pg"]}:</strong> {E(sep.join(pg))}</p>'
    )


def build(lang):
    T = ZH if lang == "zh" else EN
    nav = "\n".join(f'    <a href="#{k}">{E(v)}</a>' for k, v in T["nav"])
    chips = "\n".join(f"      <li>{E(x)}</li>" for x in T["research"])
    ug_html, pg_html = render_courses(lang, T)

    return f"""<!DOCTYPE html>
<html lang="{T['html_lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(T['title'])}</title>
<meta name="description" content="{E(T['desc'])}">
<link rel="canonical" href="{T['canonical']}">
<link rel="alternate" hreflang="zh-CN" href="{T['alt_zh']}">
<link rel="alternate" hreflang="en" href="{T['alt_en']}">
<link rel="alternate" hreflang="x-default" href="{T['alt_zh']}">
<link rel="icon" href="{T['icon']}" type="image/svg+xml">
<link rel="stylesheet" href="{T['css']}">
</head>
<body>
<a class="skip" href="#main">{E(T['skip'])}</a>

<header class="site-header">
  <div class="wrap header-row">
    <div class="identity">
      <h1 class="name">{T['name']}</h1>
      <p class="role">{T['role']}</p>
      <p class="meta">{T['meta']}</p>
    </div>
    <a class="lang-switch" href="{T['switch_href']}" lang="{T['switch_lang']}">{T['switch_label']}</a>
  </div>
</header>

<nav class="toc" aria-label="{E(T['nav_label'])}">
  <div class="wrap">
{nav}
  </div>
</nav>

<main id="main" class="wrap">

  <section id="about">
    <h2>{E(T['h_about'])}</h2>
    <p class="lead">{E(T['about'])}</p>
  </section>

  <section id="research">
    <h2>{E(T['h_research'])}</h2>
    <ul class="chips">
{chips}
    </ul>
  </section>

  <section id="pubs">
    <h2>{E(T['h_pubs'])}</h2>
{render_pubs(lang)}
  </section>

  <section id="books">
    <h2>{E(T['h_books'])}</h2>
{render_books(lang)}
  </section>

  <section id="grants">
    <h2>{E(T['h_grants'])}</h2>
{render_grants(lang, RESEARCH_GRANTS, T)}
  </section>

  <section id="awards">
    <h2>{E(T['h_awards'])}</h2>
{render_achievements(lang, RESEARCH_AWARDS)}
  </section>

  <section id="teaching">
    <h2>{E(T['h_teaching'])}</h2>
    {ug_html}
    {pg_html}
    <h3>{E(T['h_tgrants'])}</h3>
{render_grants(lang, TEACHING_GRANTS, T)}
    <h3>{E(T['h_tach'])}</h3>
{render_achievements(lang, TEACHING_ACHIEVEMENTS)}
  </section>

  <section id="contact">
    <h2>{E(T['h_contact'])}</h2>
    <div class="contact">
      <dl>
        <dt>{E(T['label_email'])}</dt>
        <dd><a href="mailto:zhangxf568@foxmail.com">zhangxf568@foxmail.com</a></dd>
        <dt>{E(T['label_github'])}</dt>
        <dd><a href="https://github.com/shawfee" rel="me">github.com/shawfee</a></dd>
        <dt>{E(T['label_gitee'])}</dt>
        <dd><a href="https://gitee.com/shawfee" rel="me">gitee.com/shawfee</a></dd>
      </dl>
    </div>
  </section>

</main>

<footer class="site-footer">
  <div class="wrap">
    <p>{T['footer1']}</p>
    <p>{T['footer2']}</p>
  </div>
</footer>

</body>
</html>
"""


def main():
    zh = build("zh")
    en = build("en")
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(zh)
    with open(os.path.join(ROOT, "en", "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(en)
    print("index.html", len(zh), "bytes; en/index.html", len(en), "bytes")


if __name__ == "__main__":
    main()

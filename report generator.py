import os

# 1. 实验数据结构化存储
experiments = [
    {
        "stage": "Standard (Model1)",
        "params": "n_embd=128, n_layer=3",
        "speed": "Fast",
        "quality": "High noise, fragmented syntax, lacks logical flow."
    },
    {
        "stage": "Context Extension (Model2)",
        "params": "Increased Context Length",
        "speed": "Moderate",
        "quality": "Extended coherence, but severe hallucinations."
    },
    {
        "stage": "Increased Model Size (Model3)",
        "params": "n_embd=256, n_head=6, n_layer=6, dropout=0.1",
        "speed": "Slower (Compute Intensive)",
        "quality": "Emergence of dramatic structure and improved grammar."
    }
]

# 2. 生成 HTML 的内容
def generate_html_report(data):
    # 构建表格行
    rows = ""
    for exp in data:
        rows += f"""
        <tr>
            <td>{exp['stage']}</td>
            <td>{exp['params']}</td>
            <td>{exp['speed']}</td>
            <td>{exp['quality']}</td>
        </tr>
        """

    html_content = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <style>
            body {{ font-family: sans-serif; line-height: 1.6; color: #333; max-width: 800px; margin: 40px auto; }}
            h1 {{ border-bottom: 2px solid #3498db; color: #2c3e50; }}
            table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
            th, td {{ border: 1px solid #ddd; padding: 12px; text-align: left; }}
            th {{ background-color: #f8f9fa; }}
            .sample {{ background: #f4f4f4; padding: 15px; border-left: 5px solid #3498db; margin: 15px 0; }}
            .col figcaption {{
                text-align: center;
                margin-top: 10px;
                font-size: 0.9em;
                color: #555;
                }}
        </style>
    </head>
    <body>
        <h1>Transformer Experiment Report</h1>
        <p><strong>Author:</strong> Jian Lin</p>
        <h2>1. Experimental Parameter Comparison</h2>
        <table>
            <tr><th>Stage</th><th>Parameters</th><th>Convergence Speed</th><th>Quality</th></tr>
            {rows}
        </table>
        
        <h2>2.Sample Output</h2>
        <h3>1. Standard Model1</h3>
        <div class="sample">
            <p><strong>Scaled Model Generation:</strong></p>
            To be, or not to be, that is the question:<br>
            How callings. Who's weary weet upon thy borre;<br>
            LAnd soul of him save him within; nor it words:
        </div>

        <h3>2. Context Extension Model2</h3>
        <div class="sample">
            <p><strong>Scaled Model Generation:</strong></p>
            To be, or not to be, that is the question:<br>
            She's about unere some to serve thereof;<br>
            When, you speak in drunking, call the cantinuates.<br>
        </div>

        <h3>3. Increased Model Size Model3</h3>
        <div class="sample">
            <p><strong>Scaled Model Generation:</strong></p>
            To be, or not to be, that is the question:<br>
            'It speak by thee ones; and why lay heard me thine.<br>
            Lord CGREY: A good father, in my war; we are to do.
        </div>
        
        <h2>3. Training Loss Curve</h2>
        <img src="loss_curve.png" style="width:100%;" alt="Loss Curve">
        <figcaption><strong>Standard:</strong> Baseline performance.</figcaption>
        <img src="loss_curve_context256.png" style="width:100%;" alt="Context">
        <figcaption><strong>Context:</strong> Improved coherence.</figcaption>
        <img src="loss_curve_standard.png" style="width:100%;" alt="Capacity">
        <figcaption><strong>Capacity:</strong> Emergence of structure.</figcaption>

        <h2>4. Conclusion</h2>
        <p>This report summarizes the experimental results of different transformer architectures and their impact on model performance. 
        <b>Model Size (Capacity)</b> significantly improve model performance in understanding language and start to produce sentences
        with improved coherence and fluency with cost of training time and computation.</p>
    </body>
    </html>
    """
    return html_content

# 3. 写入文件
report_html = generate_html_report(experiments)

with open("experiment_report.html", "w", encoding="utf-8") as f:
    f.write(report_html)

print("报告已生成: experiment_report.html")
print("请确保你的文件夹中包含 'loss_curve.png' 文件，以便在浏览器中正常显示图片。")
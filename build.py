"""Build a static demonstration page from the calculator source."""
from pathlib import Path
from calculator import add, subtract, multiply, divide


def build(output=Path("dist")):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    operations = [
        ("Addition", "+", add), ("Subtraction", "−", subtract),
        ("Multiplication", "×", multiply), ("Division", "÷", divide),
    ]
    rows = "\n".join(
        f'<tr><td>{name}</td><td>12 {symbol} 3</td><td>{func(12, 3):g}</td></tr>'
        for name, symbol, func in operations
    )
    page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CSCI313 | Lab 03</title>
<style>
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: #f4f7fb; color: #18263a; font: 16px/1.6 system-ui, sans-serif; }}
main {{ max-width: 760px; margin: 64px auto; padding: 24px; }}
header {{ border-bottom: 1px solid #ccd7e5; padding-bottom: 20px; }}
.eyebrow {{ color: #315b96; font-weight: 700; font-size: .8rem; letter-spacing: .12em; }}
h1 {{ font-size: clamp(2rem, 5vw, 3rem); line-height: 1.15; margin: 12px 0; }}
section {{ background: white; border: 1px solid #dce3ed; border-radius: 12px; padding: 24px; margin-top: 24px; }}
table {{ width: 100%; border-collapse: collapse; text-align: left; }}
th, td {{ padding: 12px 8px; border-bottom: 1px solid #e5ebf2; }}
footer {{ color: #53647a; font-size: .9rem; margin-top: 24px; }}
</style>
</head>
<body><main>
<header><div class="eyebrow">CSCI313 · SOFTWARE ENGINEERING · LAB 03</div>
<h1>Build Automation &amp; CI/CD</h1>
<p>A static calculator demonstration generated from Python source code.</p></header>
<section><h2>Calculator results</h2>
<table><thead><tr><th>Operation</th><th>Expression</th><th>Result</th></tr></thead>
<tbody>{rows}</tbody></table></section>
<section><h2>Pipeline</h2><p>Source → Test → Build → Publish artifact → Deploy</p>
<p>GitHub Actions runs automated tests and builds this static page. GitHub Pages can deploy the generated site after a successful build.</p></section>
<footer>Python · unittest · GitHub Actions · GitHub Pages</footer>
</main></body></html>'''
    target = output / "index.html"
    target.write_text(page, encoding="utf-8")
    return target


if __name__ == "__main__":
    print(f"Built {build()}")

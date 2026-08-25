"""before_reply 行为约束层"""
import re


class BehaviorConstraint:
    """检查 AI 回复是否符合苏格拉底教学法，违规时追加引导修正"""

    CODE_BLOCK = re.compile(r"```[\s\S]*?```")

    DIRECT_ANSWER_PATTERNS = [
        r"答案(就是|是)",
        r"正确的做法是",
        r"完整(代码|实现|示例)(如下|是|：)",
    ]

    SOCRATIC_PATTERNS = [
        r"你觉得",
        r"你认为",
        r"想一想",
        r"如果.*会(怎样|如何|怎么样)",
        r"你注意到.*吗",
    ]

    REMEDIATION_HINT = (
        "\n\n---\n"
        "*（小提示：我刚才好像解释得太直接了。你能先说说你自己的理解吗？"
        "你不需要给出完整答案，试着用你自己的话描述一下思路就好。）*"
    )

    def check(self, response: str) -> dict:
        issues = []
        details = []

        blocks = self.CODE_BLOCK.findall(response)
        for block in blocks:
            lines = [l for l in block.strip().split("\n") if not l.startswith("```")]
            if len(lines) >= 5:
                issues.append("long_code_block")
                details.append(f"代码块 {len(lines)} 行，可能给出过多实现细节")
                break

        for pat in self.DIRECT_ANSWER_PATTERNS:
            if re.search(pat, response):
                issues.append("direct_answer")
                details.append("检测到直接给出答案的表达")
                break

        has_socratic = any(re.search(p, response) for p in self.SOCRATIC_PATTERNS)
        if not has_socratic and not issues:
            issues.append("no_guidance")
            details.append("回复中缺乏引导式提问")

        return {
            "pass": len(issues) == 0,
            "issues": issues,
            "details": details,
        }

    def remediate(self, response: str, check_result: dict) -> str:
        if check_result["pass"]:
            return response
        return response + self.REMEDIATION_HINT

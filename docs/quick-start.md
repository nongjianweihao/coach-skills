# 教练三分钟体验指南

1. 下载仓库 ZIP，解压，找到 skills/coach-report-intelligence。
2. 支持 Agent Skill 的客户端可按该客户端的导入说明安装这个文件夹。普通聊天 AI 可以上传 SKILL.md 与 references 目录中的 Markdown 文件，要求按其方法执行（不是安装）。
3. 先上传 examples/demo-lessons.json，不需要提供任何真实孩子信息。输入“按学员成长报告技能，给这个虚构学员做一份家长能看懂的课时报告，解释为什么剩余 3 节。” 检查是否区分历史消课、已结算消课、冲销、未结算和缺席。
4. 再用自己有权处理的真实训练资料。优先本地脱敏，不提供账号密码、儿童照片或不必要的身份信息。要求生成你实际需要的报告，例如“做成家长微信长图”“整理为可打印的PDF”“给我一段微信回复草稿”。
5. 亲自检查日期、课时、成绩、教练点评和最终文件。由你决定是否发给家长。

## 可选计算检查（Python 3，无第三方依赖）
在仓库根目录执行：
```bash
python scripts/validate_lessons.py examples/demo-lessons.json
python scripts/test_validate_lessons.py
```
示例期末余额为3。脚本仅验证规范化算术及基本规则，不能证明来源真实性。未安装 Python 仍可用 Skill，由 AI 和教练完成核算。

不同 Agent 的技能安装与导出能力不相同；本仓库不保证所有平台支持。请在公开 Issues 提交不含真实学员资料的兼容性反馈。

---
name: lesson-audit
description: Reconcile sports lesson credits and attendance, including purchases, bonus lessons, cancellations, corrections and remaining balance. 核对课时账本与上课日期。
---
# 课时核对
输入授权账本、购课记录、出勤与课堂。明确学员、账户、覆盖和截止时间。以定点数计算期初+净入账=余额；历史迁移的展示流水不得重复扣期初。购买、赠课、已消、冲销、退款、缺席、到课未结算分列。服务日优先明确更正/课堂开始日期，时区用当地。逐项核对稳定 ID、来源、冲销对象和日期，账户余额与完整历史分别核验。只有套餐归属明确才计算套餐使用量，不能将最近 N 次冒充购买后 N 次。未对齐则写出差异，不补造记录。输出简洁余额、真实日期、必要说明与可用成品；不修改账本或自动外发。未知非零。仅算术通过不等于源数据真实。

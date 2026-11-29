# 证据来源与语义

全部 CI／发布／部署／扫描事件是显式模拟数据，record_kind 均为 explicit-simulation。时间统一带 +08:00，不能当成实际 GitHub 发布时间或已经在虚拟机采集的网络记录。记录中的产物摘要、字节数与 source_commit 来自本次真实生成结果。

legacy-diagnostic.stub 是 LEGACY-DIAG 的不可执行结构替身，represented_route 仅描述场景映射；它不是 PHP 后门。不能要求选手在公网或附件上访问不存在的实际诊断入口。

“公开产物可获得窗口”仅指 release-audit 中 asset-published 至同一产物 asset-withdrawn 的半开区间，不等于删除已下载副本。

“部署入口可访问窗口”以 deployment-audit 中该路由确认 enabled 至确认 disabled 的半开区间定义。上游撤回、关闭确认、修复版本发布和实际部署是不同事件。

ZIP 内部时间为固定封装值，不参与时序作答。没有日志证明的下载者、访问行为、资料外传和自然人归责，不能凭包内容或模拟发布记录推断。

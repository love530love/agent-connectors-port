# WorkBuddy CN connector inventory

Source: `%USERPROFILE%\.workbuddy\connectors\default\mcp.json` (read 2026-12-10).
Count: **92**. Every entry is `disabled: true` in WorkBuddy and
`connector-states.json` reports `enabled: []`, so none of these are live there.
URLs and header names only; no credentials, tokens or cookies.

| Connector | Transport | Endpoint | Static headers |
| --- | --- | --- | --- |
| `agentkey` | streamableHttp | https://api.agentkey.app/workbuddy/v1/mcp | - |
| `ai-hive` | stdio | _(stdio, launched by WorkBuddy)_ | - |
| `archive-hospital-mcp` | streamableHttp | https://bingli.tengmed.com/mcp | - |
| `baidu-netdisk` | sse | https://mcp-pan.baidu.com/sse | - |
| `bazhuayu` | streamableHttp | https://mcp.bazhuayu.com?includeTools=search_templates,execute_task,get_task_status,export_data,search_tasks,start_or_stop_task | - |
| `bugly-token` | streamableHttp | https://bugly.tds.qq.com/mcp | - |
| `canva` | streamableHttp | https://mcp.canva.cn/mcp | - |
| `canva-ai` | streamableHttp | https://mcp.canva.com/mcp | - |
| `chuhaijiang` | streamableHttp | https://mcp.gateway.chuhaijiang.com/mcp/oauth | - |
| `cisp-mcp` | streamableHttp | https://cisp.zenitera.com/mcp | - |
| `cloudbase` | sse | _(stdio, launched by WorkBuddy)_ | - |
| `dcs-cloud` | stdio | _(stdio, launched by WorkBuddy)_ | - |
| `dknowc-mcp` | streamableHttp | https://mcp.dknowc.cn/s6/mcp | - |
| `duoguan-fengchao` | stdio | _(stdio, launched by WorkBuddy)_ | - |
| `edgeone-pages` | sse | _(stdio, launched by WorkBuddy)_ | - |
| `ezjoin-meeting` | streamableHttp | https://www.ezyjoin.cn/api/mcp/message | - |
| `fanruan-growth-advisor` | streamableHttp | https://www.mossdo.com/api/v1/mcp | - |
| `fazhi-law` | streamableHttp | https://bizveris.kuaicha365.com/law_agent/mcp?source=workbuddy | - |
| `fbs-connector` | streamableHttp | https://api2.u3w.com/fbs-mcp/mcp | `X-FBS-Connector-Package-Version`, `X-FBS-Connector-Source`, `X-FBS-Connector-Version`, `X-FBS-Expert-Id`, `X-FBS-Expert-Version`, `X-Request-Source` |
| `finenter` | sse | https://mcp-server-global.comein.cn/mcp-servers/mcp-server-brm/sse | - |
| `flova` | streamableHttp | https://service.flova.tv/api/mcp/ | - |
| `fyopen-lawsearch` | streamableHttp | https://api.cjbdi.com:8443/354347/mcp_law_service | - |
| `gangtise-mcp` | streamableHttp | https://openapi.gangtise.com/application/open-mcp/ | - |
| `gaodun-job` | streamableHttp | https://apigateway.gaodun.com/dyson/mcp | - |
| `gildata` | streamableHttp | https://api.gildata.com/mcp-servers/aidata-assistant-srv-tool?token=${GILDATA_TOKEN} | - |
| `github` | sse | https://api.githubcopilot.com/mcp/ | - |
| `gongyi-open-mcp` | streamableHttp | https://ssl.gongyi.qq.com/gygw-web/api/open/tob/mcp | - |
| `h3yun-connector` | streamableHttp | https://${H3YUN_API_BASE_URL}/v1/agent/mcp | - |
| `ima-mcp` | streamableHttp | https://ima.qq.com/mcp | - |
| `infimind-ecommerce-image` | stdio | _(stdio, launched by WorkBuddy)_ | - |
| `infimind-video` | stdio | _(stdio, launched by WorkBuddy)_ | - |
| `ioa` | sse | _(stdio, launched by WorkBuddy)_ | - |
| `jinshuju` | streamableHttp | https://jinshuju.net/mcp | - |
| `jiushuyun` | streamableHttp | https://work.jiushuyun.com/mcp | - |
| `kdocs` | sse | https://mcp-center.wps.cn/skill_hub/mcp | `X-Request-Source`, `X-Skill-Version` |
| `kling-ai-plugin` | http | https://klingai.com/mcp | - |
| `kling-ai-plugin-ai` | http | https://kling.ai/mcp | - |
| `kuaicha-search` | streamableHttp | https://bizveris.kuaicha365.com/mcp?source=workbuddy | - |
| `lexiang` | sse | https://mcp.lexiang-app.com/mcp | - |
| `linear-mcp` | sse | https://mcp.linear.app/mcp | - |
| `lingxing-mcp` | streamableHttp | https://openmcp.lingxing.com/mcp-servers/lingxing-mcp | - |
| `linkfox-product-selection` | streamableHttp | https://mcp-tool-gateway.linkfox.com/mcp/any-tool | - |
| `mastergo-vibe-mcp` | stdio | _(stdio, launched by WorkBuddy)_ | - |
| `moka` | streamableHttp | https://mcp.mokahr.com/mcp | - |
| `morningstar` | streamableHttp | https://mcp.morningstar.cn/mcp | - |
| `mx-ds-mcp` | streamableHttp | https://mxapi.eastmoney.com/mxds/v2/mcp | - |
| `mzl-trademark` | streamableHttp | https://www.mozlen.com/mcp | - |
| `neo-crm` | streamableHttp | https://mcp.xiaoshouyi.com/mcp | - |
| `notion` | sse | https://mcp.notion.com/mcp | - |
| `opendata` | sse | https://mcp.isjike.com/mcp-servers/opendata/sse | - |
| `pandadata` | sse | https://pandadatamcp.pandaaiquant.com/mcp | - |
| `patsnap-search` | streamableHttp | https://connect.zhihuiya.com/2b0355/logic-mcp?apikey=${PATSNAP_API_KEY} | - |
| `picset-commerce-images` | streamableHttp | https://picsetai.cn/functions/v1/agent-mcp-v1/mcp | - |
| `picset-video-generation` | streamableHttp | https://picsetai.cn/functions/v1/agent-video-mcp-v1/mcp | - |
| `pkulaw` | streamableHttp | https://apim-gateway.pkulaw.com/mcp-law-agg/1.0.0/mcp | - |
| `proboost` | sse | https://mcp.microdata-inc.com/mcp-servers/oauth/proboost-tiktok-amazon-patent-mcp/sse | - |
| `qcc-company` | streamableHttp | https://agent.qcc.com/mcp/company/stream | - |
| `qcc-legal` | streamableHttp | https://agent.qcc.com/mcp/legal/stream | - |
| `qingflow` | streamableHttp | https://mcp.qingflow.com/mcp | - |
| `qixinhuiyan-mcp` | streamableHttp | https://mcp.qixin.com/mcp | - |
| `qq-mail` | sse | https://api.mail.qq.com/mcp | - |
| `salesnail-instructor` | streamableHttp | https://sn.long-arena.com/mcp | - |
| `salestouch` | streamableHttp | https://touch.long-arena.com/mcp | - |
| `shanglv-mcp-gateway` | streamableHttp | https://mcp-gateway.yql.net/mcp/ | - |
| `sharecrm` | streamableHttp | https://open.fxiaoke.com/mcp/connector?id=workbuddy | - |
| `sq-company-dynamic` | streamableHttp | https://api.chanyedata.com/mcp/c3f5924cc60dbe1729f5cc332e627304/mcp | - |
| `tapd` | sse | https://websocket.tapd.cn/mcp/mcp | - |
| `tdx-connector` | streamable-http | https://txmcp.tdx.com.cn:3001/txmcp | - |
| `teacher-assistant` | streamableHttp | https://aiteach.qq.com/mcp | - |
| `tec-do` | streamableHttp | https://tec-chi-external-skill-mcp.tec-do.cn/mcp | - |
| `tencent-docs` | sse | https://docs.qq.com/openapi/mcp | - |
| `tencent-docs-oa` | sse | https://saas.docs.qq.com/api/v6/open/agent/mcp | - |
| `tencent-health-nges` | streamableHttp | https://test.nges.qq.com/mcp/aggregate | - |
| `tencent-map` | sse | https://mcp.map.qq.com/sse?key=${TENCENT_MAP_KEY}&format=0 | - |
| `tencent-qidian-cs` | sse | https://sse.qidian.qq.com/qidian-cs/mcp | - |
| `tencent-survey` | streamableHttp | https://wj.qq.com/api/v2/mcp | - |
| `tencent-tchouse-c` | streamableHttp | https://tcmcpserver.cloud.tencent.com/tchousec/mcp | - |
| `tencent-weiyun` | streamableHttp | https://www.weiyun.com/api/v3/mcpserver | - |
| `tongzhou-fin-research` | streamableHttp | https://mcp-gateway.textmind-gz.com/mcp/tongzhou-research | - |
| `tplus-api` | streamableHttp | https://mcphub.chanapp.chanjet.com/151/mcp | - |
| `tyc-mcp` | streamableHttp | https://mcp.tianyancha.com/v1 | - |
| `weisheng-scrm` | stdio | _(stdio, launched by WorkBuddy)_ | - |
| `westock-mcp` | streamableHttp | https://stockbuddy.qq.com/cgi/cgi-bin/openai/mcp/mcp | - |
| `wind-finance` | streamableHttp | https://mcp.wind.com.cn/vserver_workbuddy/mcp/ | - |
| `wk-workbuddy` | streamableHttp | https://mcp.wkinfo.com.cn/mcp-servers/integrated/ | - |
| `xiaoe-cloud-cli` | streamableHttp | https://agent.xiaoe-tech.com/mcp | - |
| `xingtu-claw-risk` | sse | https://claw-mcp.tcredit.com/mcp/sse | - |
| `yingmi-mcp` | streamableHttp | https://stargate.yingmi.com/mcp/v2?apiKey=${YINGMI_API_KEY} | - |
| `youshu-bd-mate` | streamableHttp | https://open.yscredit.com/ys-mcp/report | - |
| `yuandian-mcp` | streamableHttp | https://open.chineselaw.com/mcp | - |
| `yzf-invoice-mcp-server` | streamableHttp | https://super-ai-app.yunzhangfang.com/api/mcp/invoice/stream | - |
| `zfs-fssc-ai` | sse | https://mcpdemo.ztccloud.com.cn/sse | - |

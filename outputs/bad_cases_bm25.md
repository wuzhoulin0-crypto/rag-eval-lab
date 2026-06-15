# Bad Cases - bm25

Total bad cases: 6

## 1. wrong_route
- Query: `订单一般什么时候发货？`
- Expected route: `rag` / Predicted route: `tool`
- Expected chunk: `policy_shipping_delivery`
- Top results:

## 2. correct_chunk_rank_too_low
- Query: `PB100 充不进去电怎么办？`
- Expected route: `rag` / Predicted route: `rag`
- Expected chunk: `sop_troubleshooting_not_charging`
- Top results:
  - `1` `policy_warranty_powerbank` score=17.731554 title=充电宝质保规则
  - `2` `sop_troubleshooting_overheat` score=15.962992 title=充电宝异常发热
  - `3` `sop_troubleshooting_phone_not_charging` score=15.005487 title=手机无法被充电宝充电
  - `4` `sop_troubleshooting_not_charging` score=14.786163 title=充电宝无法充电
  - `5` `policy_after_sales_15day_exchange` score=13.232693 title=15 天质量问题换货

## 3. false_accept_should_reject
- Query: `帮我算一下 234 乘以 89`
- Expected route: `reject` / Predicted route: `rag`
- Expected chunk: ``
- Top results:
  - `1` `faq_pb100_flight` score=4.094135 title=PB100 可以带上飞机吗？
  - `2` `faq_cable_in_box` score=3.117996 title=包装内是否有数据线
  - `3` `policy_invoice` score=3.060838 title=发票规则
  - `4` `faq_pb200_flight` score=1.906122 title=PB200 可以带上飞机吗？
  - `5` `policy_refund_process` score=1.521143 title=退款处理流程

## 4. wrong_route
- Query: `订单发货后怎么查询物流？`
- Expected route: `rag` / Predicted route: `tool`
- Expected chunk: `policy_shipping_delivery`
- Top results:

## 5. wrong_route
- Query: `PB100 在哪个仓库？`
- Expected route: `tool` / Predicted route: `rag`
- Expected chunk: `tool_inventory_pb100`
- Top results:
  - `1` `tool_inventory_pb100` score=23.944594 title=PB100 库存工具返回
  - `2` `tool_inventory_pb300` score=20.570292 title=PB300 库存工具返回
  - `3` `tool_inventory_pb200` score=20.378161 title=PB200 库存工具返回
  - `4` `tool_order_od100002` score=18.401959 title=OD100002 订单物流工具返回
  - `5` `policy_refund_process` score=18.130997 title=退款处理流程

## 6. wrong_route
- Query: `OD100001 预计什么时候送到？`
- Expected route: `tool` / Predicted route: `rag`
- Expected chunk: `tool_order_od100001`
- Top results:
  - `1` `tool_order_od100001` score=15.417289 title=OD100001 订单物流工具返回
  - `2` `tool_order_od100002` score=8.120716 title=OD100002 订单物流工具返回
  - `3` `tool_inventory_pb300` score=2.193653 title=PB300 库存工具返回
  - `4` `product_pb100_detail` score=2.148202 title=VoltGo PB100 商品详情
  - `5` `policy_shipping_delivery` score=2.093605 title=物流配送规则

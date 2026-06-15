# Bad Cases - tfidf

Total bad cases: 6

## 1. wrong_route
- Query: `订单一般什么时候发货？`
- Expected route: `rag` / Predicted route: `tool`
- Expected chunk: `policy_shipping_delivery`
- Top results:

## 2. correct_chunk_rank_too_low
- Query: `买充电宝会送 C-C 线吗？`
- Expected route: `rag` / Predicted route: `rag`
- Expected chunk: `faq_cable_in_box`
- Top results:
  - `1` `faq_pb300_plugin` score=0.267633 title=PB300 需要自带线吗？
  - `2` `sop_troubleshooting_not_charging` score=0.254103 title=充电宝无法充电
  - `3` `sop_troubleshooting_phone_not_charging` score=0.216942 title=手机无法被充电宝充电
  - `4` `faq_cable_in_box` score=0.120938 title=包装内是否有数据线
  - `5` `product_pb200_detail` score=0.108811 title=VoltGo PB200 商品详情

## 3. false_accept_should_reject
- Query: `帮我算一下 234 乘以 89`
- Expected route: `reject` / Predicted route: `rag`
- Expected chunk: ``
- Top results:
  - `1` `faq_pb100_flight` score=0.134006 title=PB100 可以带上飞机吗？
  - `2` `policy_invoice` score=0.069585 title=发票规则
  - `3` `faq_cable_in_box` score=0.059755 title=包装内是否有数据线
  - `4` `faq_pb200_flight` score=0.056796 title=PB200 可以带上飞机吗？
  - `5` `policy_refund_process` score=0.031208 title=退款处理流程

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
  - `1` `tool_inventory_pb100` score=0.611646 title=PB100 库存工具返回
  - `2` `tool_inventory_pb200` score=0.475451 title=PB200 库存工具返回
  - `3` `tool_inventory_pb300` score=0.462453 title=PB300 库存工具返回
  - `4` `tool_order_od100002` score=0.304038 title=OD100002 订单物流工具返回
  - `5` `policy_refund_process` score=0.233379 title=退款处理流程

## 6. wrong_route
- Query: `OD100001 预计什么时候送到？`
- Expected route: `tool` / Predicted route: `rag`
- Expected chunk: `tool_order_od100001`
- Top results:
  - `1` `tool_order_od100001` score=0.301654 title=OD100001 订单物流工具返回
  - `2` `tool_order_od100002` score=0.142854 title=OD100002 订单物流工具返回
  - `3` `tool_inventory_pb300` score=0.038684 title=PB300 库存工具返回
  - `4` `product_pb100_detail` score=0.037124 title=VoltGo PB100 商品详情
  - `5` `policy_shipping_delivery` score=0.032173 title=物流配送规则

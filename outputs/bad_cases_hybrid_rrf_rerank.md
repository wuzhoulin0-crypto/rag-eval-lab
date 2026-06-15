# Bad Cases - hybrid_rrf_rerank

Total bad cases: 5

## 1. wrong_route
- Query: `订单一般什么时候发货？`
- Expected route: `rag` / Predicted route: `tool`
- Expected chunk: `policy_shipping_delivery`
- Top results:

## 2. false_accept_should_reject
- Query: `帮我算一下 234 乘以 89`
- Expected route: `reject` / Predicted route: `rag`
- Expected chunk: ``
- Top results:
  - `1` `faq_pb100_flight` score=0.032787 title=PB100 可以带上飞机吗？
  - `2` `faq_cable_in_box` score=0.032002 title=包装内是否有数据线
  - `3` `policy_invoice` score=0.032002 title=发票规则
  - `4` `faq_pb200_flight` score=0.03125 title=PB200 可以带上飞机吗？
  - `5` `policy_refund_process` score=0.030769 title=退款处理流程

## 3. wrong_route
- Query: `订单发货后怎么查询物流？`
- Expected route: `rag` / Predicted route: `tool`
- Expected chunk: `policy_shipping_delivery`
- Top results:

## 4. wrong_route
- Query: `PB100 在哪个仓库？`
- Expected route: `tool` / Predicted route: `rag`
- Expected chunk: `tool_inventory_pb100`
- Top results:
  - `1` `tool_inventory_pb100` score=0.112787 title=PB100 库存工具返回
  - `2` `tool_inventory_pb300` score=0.032002 title=PB300 库存工具返回
  - `3` `tool_inventory_pb200` score=0.032002 title=PB200 库存工具返回
  - `4` `tool_order_od100002` score=0.03125 title=OD100002 订单物流工具返回
  - `5` `policy_refund_process` score=0.030769 title=退款处理流程

## 5. wrong_route
- Query: `OD100001 预计什么时候送到？`
- Expected route: `tool` / Predicted route: `rag`
- Expected chunk: `tool_order_od100001`
- Top results:
  - `1` `tool_order_od100001` score=0.032787 title=OD100001 订单物流工具返回
  - `2` `tool_order_od100002` score=0.032258 title=OD100002 订单物流工具返回
  - `3` `tool_inventory_pb300` score=0.031746 title=PB300 库存工具返回
  - `4` `product_pb100_detail` score=0.03125 title=VoltGo PB100 商品详情
  - `5` `policy_shipping_delivery` score=0.030769 title=物流配送规则

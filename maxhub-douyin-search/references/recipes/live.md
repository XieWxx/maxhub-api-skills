# Recipe: 直播 / Live

> 直播域编排链路，覆盖直播排行、弹幕、ID 转换和直播状态。

---

## live_gift_rank — 看直播+送礼排行

**Inputs:** `webcast_id`
**Atomic Steps:**
1. `get_live_by_webcast` (starter) ← `webcast_id` → 输出 `$.data.room_id`
2. `get_live_gift_rank` (terminal) ← `room_id` → 输出送礼排行
**Output:** 直播流数据 + 送礼排行
**Fallback:** 第 1 步失败：STOP；第 2 步失败：返回直播流 + "排行暂不可取"

---

## live_danmaku_ws — 看直播+弹幕

**Inputs:** `webcast_id`、`user_unique_id`（缺少时不要猜测）
**Atomic Steps:**
1. `get_live_by_webcast` (starter) ← `webcast_id` → 输出 `$.data.room_id`
2. `get_live_im` (relay) ← `room_id` + `user_unique_id` → 输出弹幕 WebSocket 连接信息
**Output:** 直播流数据 + 弹幕连接参数
**Fallback:** 第 2 步失败：返回直播流 + "弹幕暂不可取"

---

## webcast_to_live — webcast_id→room_id→直播流

**Inputs:** `webcast_id`
**Atomic Steps:**
1. `webcast_to_room` (relay) ← `webcast_id` → 输出 `$.data.room_id`
2. `get_live_by_room` (starter) ← `room_id` → 输出直播流数据
**Output:** 直播流数据
**Fallback:** 第 1 步失败：STOP

---

## uid_live_status — uid→直播状态+直播流

**Inputs:** `uid`
**Atomic Steps:**
1. `get_live_status` (starter) ← `uid` → 输出 `$.data.room_id`
2. `get_live_by_room` (starter) ← `room_id` → 输出直播流数据
**Output:** 直播状态 + 直播流数据
**Fallback:** 第 1 步返回未开播：STOP，告知用户

---

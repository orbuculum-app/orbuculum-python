# BotTurn

A stored turn, as kept: `text`, `error` and `tool_calls` with secrets replaced by `[redacted]`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**conversation_id** | **str** |  | 
**user_id** | **int** | The author | 
**channel** | **str** |  | 
**message_id** | **str** |  | [optional] 
**role** | **str** |  | 
**text** | **str** |  | [optional] 
**tool_calls** | [**List[BotTurnToolCallsInner]**](BotTurnToolCallsInner.md) |  | [optional] 
**change_set_id** | **int** |  | [optional] 
**model** | **str** |  | [optional] 
**effort** | **str** |  | [optional] 
**usage** | [**BotTurnUsage**](BotTurnUsage.md) |  | [optional] 
**latency_ms** | **int** |  | [optional] 
**outcome** | **str** |  | [optional] 
**error** | **str** |  | [optional] 
**policy_version** | **str** |  | [optional] 
**created_at** | **datetime** |  | 

## Example

```python
from orbuculum_client.models.bot_turn import BotTurn

# TODO update the JSON string below
json = "{}"
# create an instance of BotTurn from a JSON string
bot_turn_instance = BotTurn.from_json(json)
# print the JSON string representation of the object
print(BotTurn.to_json())

# convert the object into a dict
bot_turn_dict = bot_turn_instance.to_dict()
# create an instance of BotTurn from a dict
bot_turn_from_dict = BotTurn.from_dict(bot_turn_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



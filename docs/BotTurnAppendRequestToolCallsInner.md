# BotTurnAppendRequestToolCallsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**arguments** | **Dict[str, object]** |  | [optional] 
**result** | **object** | The tool&#39;s answer, usually JSON text | [optional] 
**is_error** | **bool** |  | [optional] 

## Example

```python
from orbuculum_client.models.bot_turn_append_request_tool_calls_inner import BotTurnAppendRequestToolCallsInner

# TODO update the JSON string below
json = "{}"
# create an instance of BotTurnAppendRequestToolCallsInner from a JSON string
bot_turn_append_request_tool_calls_inner_instance = BotTurnAppendRequestToolCallsInner.from_json(json)
# print the JSON string representation of the object
print(BotTurnAppendRequestToolCallsInner.to_json())

# convert the object into a dict
bot_turn_append_request_tool_calls_inner_dict = bot_turn_append_request_tool_calls_inner_instance.to_dict()
# create an instance of BotTurnAppendRequestToolCallsInner from a dict
bot_turn_append_request_tool_calls_inner_from_dict = BotTurnAppendRequestToolCallsInner.from_dict(bot_turn_append_request_tool_calls_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



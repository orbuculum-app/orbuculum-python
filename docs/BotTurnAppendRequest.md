# BotTurnAppendRequest

One turn of the chat bot: the user's message, or one model call's answer with its tool calls, model and usage. The author is the JWT user; no field names a user. Unknown top-level keys are ignored; a wrong type is refused (no coercion).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**workspace_id** | **int** |  | 
**conversation_id** | **str** | The conversation, unique within the workspace; all its turns have one author | 
**channel** | **str** |  | 
**role** | **str** |  | 
**message_id** | **str** | The channel&#39;s message id | [optional] 
**text** | **str** |  | [optional] 
**tool_calls** | [**List[BotTurnAppendRequestToolCallsInner]**](BotTurnAppendRequestToolCallsInner.md) | The tool calls of a model answer, each &#x60;{id, name, arguments, result, is_error}&#x60;; &#x60;result&#x60; is the tool&#39;s answer, usually JSON text | [optional] 
**change_set_id** | **int** | The change set the turn wrote, stored as given (no existence check) | [optional] 
**model** | **str** | The model of this call; required when usage carries a count | [optional] 
**effort** | **str** |  | [optional] 
**usage** | [**BotTurnAppendRequestUsage**](BotTurnAppendRequestUsage.md) |  | [optional] 
**latency_ms** | **int** |  | [optional] 
**outcome** | **str** | How the turn ended; null when the row ends no turn, or the answer wrote, asked and proposed nothing and did not fail | [optional] 
**error** | **str** | The reason of a failed or refused turn | [optional] 
**policy_version** | **str** |  | [optional] 

## Example

```python
from orbuculum_client.models.bot_turn_append_request import BotTurnAppendRequest

# TODO update the JSON string below
json = "{}"
# create an instance of BotTurnAppendRequest from a JSON string
bot_turn_append_request_instance = BotTurnAppendRequest.from_json(json)
# print the JSON string representation of the object
print(BotTurnAppendRequest.to_json())

# convert the object into a dict
bot_turn_append_request_dict = bot_turn_append_request_instance.to_dict()
# create an instance of BotTurnAppendRequest from a dict
bot_turn_append_request_from_dict = BotTurnAppendRequest.from_dict(bot_turn_append_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



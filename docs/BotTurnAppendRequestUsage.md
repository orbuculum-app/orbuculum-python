# BotTurnAppendRequestUsage

Token counts of this call; an unknown key is refused (422). All four null is the same as absent

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**input_tokens** | **int** |  | [optional] 
**output_tokens** | **int** |  | [optional] 
**cache_read_tokens** | **int** |  | [optional] 
**cache_write_tokens** | **int** |  | [optional] 

## Example

```python
from orbuculum_client.models.bot_turn_append_request_usage import BotTurnAppendRequestUsage

# TODO update the JSON string below
json = "{}"
# create an instance of BotTurnAppendRequestUsage from a JSON string
bot_turn_append_request_usage_instance = BotTurnAppendRequestUsage.from_json(json)
# print the JSON string representation of the object
print(BotTurnAppendRequestUsage.to_json())

# convert the object into a dict
bot_turn_append_request_usage_dict = bot_turn_append_request_usage_instance.to_dict()
# create an instance of BotTurnAppendRequestUsage from a dict
bot_turn_append_request_usage_from_dict = BotTurnAppendRequestUsage.from_dict(bot_turn_append_request_usage_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



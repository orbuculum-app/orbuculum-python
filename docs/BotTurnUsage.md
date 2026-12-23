# BotTurnUsage

Null when all four counts are null

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**input_tokens** | **int** |  | [optional] 
**output_tokens** | **int** |  | [optional] 
**cache_read_tokens** | **int** |  | [optional] 
**cache_write_tokens** | **int** |  | [optional] 

## Example

```python
from orbuculum_client.models.bot_turn_usage import BotTurnUsage

# TODO update the JSON string below
json = "{}"
# create an instance of BotTurnUsage from a JSON string
bot_turn_usage_instance = BotTurnUsage.from_json(json)
# print the JSON string representation of the object
print(BotTurnUsage.to_json())

# convert the object into a dict
bot_turn_usage_dict = bot_turn_usage_instance.to_dict()
# create an instance of BotTurnUsage from a dict
bot_turn_usage_from_dict = BotTurnUsage.from_dict(bot_turn_usage_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



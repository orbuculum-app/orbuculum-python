# BotUsageDay

The sum of the counts of one UTC day and model; a null count of a turn counts 0

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**day** | **date** |  | 
**model** | **str** |  | 
**input_tokens** | **int** |  | 
**output_tokens** | **int** |  | 
**cache_read_tokens** | **int** |  | 
**cache_write_tokens** | **int** |  | 

## Example

```python
from orbuculum_client.models.bot_usage_day import BotUsageDay

# TODO update the JSON string below
json = "{}"
# create an instance of BotUsageDay from a JSON string
bot_usage_day_instance = BotUsageDay.from_json(json)
# print the JSON string representation of the object
print(BotUsageDay.to_json())

# convert the object into a dict
bot_usage_day_dict = bot_usage_day_instance.to_dict()
# create an instance of BotUsageDay from a dict
bot_usage_day_from_dict = BotUsageDay.from_dict(bot_usage_day_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



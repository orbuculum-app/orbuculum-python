# UserLocaleOption


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** |  | 
**name** | **str** | The language&#39;s own name. | 

## Example

```python
from orbuculum_client.models.user_locale_option import UserLocaleOption

# TODO update the JSON string below
json = "{}"
# create an instance of UserLocaleOption from a JSON string
user_locale_option_instance = UserLocaleOption.from_json(json)
# print the JSON string representation of the object
print(UserLocaleOption.to_json())

# convert the object into a dict
user_locale_option_dict = user_locale_option_instance.to_dict()
# create an instance of UserLocaleOption from a dict
user_locale_option_from_dict = UserLocaleOption.from_dict(user_locale_option_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# GetMenuConfig200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **int** |  | [optional] 
**data** | **object** | Category/entity/account tree with balances, permissions, and sorting preferences. Account rows (categories[].entities[].accounts[]) carry currency_name (the stored currency name, may be a sign such as &#39;$&#39;) and currency_code (its ISO code, e.g. &#39;USD&#39;). An account&#39;s balance is null when the requesting role may not see it (can_show_balance is then false); an entity&#39;s balance sums only the accounts whose balance the role may see, and is null when there is none. Account rows also carry kind (as Account.kind: debt, asset or null; treat an unknown code as null), balance_confirmed_at, balance_confirmed_amount and balance_confirmed_by (as on schema Account: null when never confirmed or when the role may not see the balance) and can_confirm_balance: true exactly when POST /api/account/confirm-balances would answer neither forbidden nor not_available for that account. | [optional] 

## Example

```python
from orbuculum_client.models.get_menu_config200_response import GetMenuConfig200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetMenuConfig200Response from a JSON string
get_menu_config200_response_instance = GetMenuConfig200Response.from_json(json)
# print the JSON string representation of the object
print(GetMenuConfig200Response.to_json())

# convert the object into a dict
get_menu_config200_response_dict = get_menu_config200_response_instance.to_dict()
# create an instance of GetMenuConfig200Response from a dict
get_menu_config200_response_from_dict = GetMenuConfig200Response.from_dict(get_menu_config200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



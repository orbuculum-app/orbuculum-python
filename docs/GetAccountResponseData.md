# GetAccountResponseData

Account data - array when getting all accounts, object when getting by ID

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | Account ID | [optional] 
**name** | **str** | Account name | [optional] 
**entity_id** | **int** | Entity ID | [optional] 
**entity_name** | **str** | Entity name | [optional] 
**entity_type** | **int** | Entity type | [optional] 
**currency_id** | **int** | Currency ID (null for some legacy accounts) | [optional] 
**type** | **int** | Account subtype | [optional] 
**type_id** | **int** | Account type id (int). Same value and meaning on every endpoint; null &#x3D; P&amp;L account | [optional] 
**kind** | **str** | What a type 1 account (Counterparty debt / Asset) holds. Codes: debt (somebody owes somebody), asset (a thing or right the person owns); null &#x3D; nobody has said, and always null on other account types. The list of codes may grow: treat an unknown code as null. | [optional] 
**hidden** | **int** | Whether the account is hidden (0 or 1) | [optional] 
**balance** | **str** | Current balance: every transaction dated at or before now counts and &#x60;done&#x60; plays no part (an overdue unconfirmed occurrence counts, a pending one not yet). Null if hidden. | [optional] 
**reconciled_up_to** | **str** | Datetime of the latest assertion note on this account whose difference is zero and that no earlier assertion note with a non-zero reconciliation adjustment precedes (derived; null when none, or when balances are hidden for the role) | [optional] 
**balance_confirmed_at** | **str** | When a person last confirmed this account&#39;s balance with POST /api/account/confirm-balances (UTC, Y-m-d H:i:s). Not a ledger entry: later transactions neither clear nor change it. Null when never confirmed, or when balances are hidden for the role. | [optional] 
**balance_confirmed_amount** | **str** | The balance that was confirmed, at the currency&#39;s precision. Null as balance_confirmed_at. | [optional] 
**balance_confirmed_by** | **int** | User id of the person who confirmed. Null as balance_confirmed_at. | [optional] 
**hide_balances** | **int** | Whether balances are hidden (0 or 1) | [optional] 
**api_id** | **str** | External API identifier | [optional] 
**import_dust_threshold** | **str** | Dust threshold for blockchain imports into this account (a decimal string in the account currency); null when the token default applies | [optional] 
**commission_enabled** | **int** | Commission enabled flag (0&#x3D;disabled, 1&#x3D;enabled) | [optional] 
**commission_account_id** | **int** | Commission account ID (null when commission disabled) | [optional] 
**commission_appliance** | **int** | Commission appliance (0 or 1) | [optional] 
**custom_commission_sender_id** | **int** | Custom commission sender ID (null when not set) | [optional] 
**has_transactions** | **bool** | Whether account has any transactions (single mode only) | [optional] 
**initial_balance** | **str** | Initial balance amount (single mode only) | [optional] 
**limited** | **bool** | Account limitation flag | [optional] 
**is_system** | **bool** | True for a system account (the account or its entity is marked system): it is kept by the program, is not money the user holds and cannot be changed or deleted. | [optional] [readonly] 
**tags** | **List[int]** | Array of account_group_id values | [optional] 

## Example

```python
from orbuculum_client.models.get_account_response_data import GetAccountResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of GetAccountResponseData from a JSON string
get_account_response_data_instance = GetAccountResponseData.from_json(json)
# print the JSON string representation of the object
print(GetAccountResponseData.to_json())

# convert the object into a dict
get_account_response_data_dict = get_account_response_data_instance.to_dict()
# create an instance of GetAccountResponseData from a dict
get_account_response_data_from_dict = GetAccountResponseData.from_dict(get_account_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



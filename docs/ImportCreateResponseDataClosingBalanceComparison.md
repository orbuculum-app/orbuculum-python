# ImportCreateResponseDataClosingBalanceComparison

The preview's typed closing balance (closing_balance / closing_balance_at) compared with the book after this import, when it was only compared: sent without assert_closing_balance, nothing was written or posted for it. Always present; null when no typed balance was compared (none was typed, the statement's own balance column was asserted, the typed balance was asserted, the session already holds its note) or when the role may not see this account's balance or a posting on it under the default label.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**closing_balance** | **str** | The typed closing balance at the account currency&#39;s precision | 
**closing_balance_at** | **str** | The moment it was compared at, in the form of the preview&#39;s reconciliation.closing_balance_at: the typed moment, or later when a statement row matched a book posting dated after it | 
**book_balance** | **str** | The account&#39;s book balance at that moment, after this import | 
**difference** | **str** | closing_balance minus book_balance, at the same precision; asserting the typed balance makes this the assertion note&#39;s difference | 
**currency_code** | **str** |  | 

## Example

```python
from orbuculum_client.models.import_create_response_data_closing_balance_comparison import ImportCreateResponseDataClosingBalanceComparison

# TODO update the JSON string below
json = "{}"
# create an instance of ImportCreateResponseDataClosingBalanceComparison from a JSON string
import_create_response_data_closing_balance_comparison_instance = ImportCreateResponseDataClosingBalanceComparison.from_json(json)
# print the JSON string representation of the object
print(ImportCreateResponseDataClosingBalanceComparison.to_json())

# convert the object into a dict
import_create_response_data_closing_balance_comparison_dict = import_create_response_data_closing_balance_comparison_instance.to_dict()
# create an instance of ImportCreateResponseDataClosingBalanceComparison from a dict
import_create_response_data_closing_balance_comparison_from_dict = ImportCreateResponseDataClosingBalanceComparison.from_dict(import_create_response_data_closing_balance_comparison_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



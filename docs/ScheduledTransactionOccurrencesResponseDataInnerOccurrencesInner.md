# ScheduledTransactionOccurrencesResponseDataInnerOccurrencesInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transaction_id** | **int** | The occurrence&#39;s main transaction: the lowest id of the series&#39; rows with this planned moment. | 
**planned_date** | **datetime** | When the schedule planned the occurrence, in the X-Timezone zone (explicit offset). | 
**var_date** | **str** | The transaction&#39;s date now, in the X-Timezone zone (explicit offset); differs from planned_date when a person moved it. A row whose time is unset keeps its stored naive &#39;Y-m-d H:i:s&#39; string, as list rows do. | 
**done** | **bool** | Whether the occurrence is done (confirmed). | 
**confirmed_at** | **datetime** | When a person or a client turned done on (UTC, …Z); null when done is off, when the row was written already done, or when it was ticked before confirmation moments were recorded. | 
**auto_confirmed** | **bool** | True when the occurrence is done, carries no confirmation moment and its scheduled transaction is itself done. That is, it was written already confirmed by the series. Computed on reading from the series&#39; done as it is now. A row written confirmed while the series was done reads false once the series is no longer done. A row a person ticked before confirmation moments were recorded (before API 0.249.0) reads true when its series is done now, and false otherwise. | 

## Example

```python
from orbuculum_client.models.scheduled_transaction_occurrences_response_data_inner_occurrences_inner import ScheduledTransactionOccurrencesResponseDataInnerOccurrencesInner

# TODO update the JSON string below
json = "{}"
# create an instance of ScheduledTransactionOccurrencesResponseDataInnerOccurrencesInner from a JSON string
scheduled_transaction_occurrences_response_data_inner_occurrences_inner_instance = ScheduledTransactionOccurrencesResponseDataInnerOccurrencesInner.from_json(json)
# print the JSON string representation of the object
print(ScheduledTransactionOccurrencesResponseDataInnerOccurrencesInner.to_json())

# convert the object into a dict
scheduled_transaction_occurrences_response_data_inner_occurrences_inner_dict = scheduled_transaction_occurrences_response_data_inner_occurrences_inner_instance.to_dict()
# create an instance of ScheduledTransactionOccurrencesResponseDataInnerOccurrencesInner from a dict
scheduled_transaction_occurrences_response_data_inner_occurrences_inner_from_dict = ScheduledTransactionOccurrencesResponseDataInnerOccurrencesInner.from_dict(scheduled_transaction_occurrences_response_data_inner_occurrences_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



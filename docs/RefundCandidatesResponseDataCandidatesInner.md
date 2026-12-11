# RefundCandidatesResponseDataCandidatesInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transaction_id** | **int** | The purchase&#39;s transaction id | 
**var_date** | **date** | The purchase&#39;s date (Y-m-d) | 
**sender_account_id** | **int** | The account that paid the purchase | 
**receiver_account_id** | **int** | The purchase&#39;s cost account (the refund&#39;s sender) | 
**comment** | **str** | The purchase&#39;s comment | 
**amount** | **str** | The purchase&#39;s amount in the cost account&#39;s currency | 
**remaining_amount** | **str** | The purchase&#39;s amount minus the refunds already linked to it, in the cost account&#39;s currency | 
**score** | **float** | Match score from 0 to 1; only candidates at or above 0.6 are returned | 

## Example

```python
from orbuculum_client.models.refund_candidates_response_data_candidates_inner import RefundCandidatesResponseDataCandidatesInner

# TODO update the JSON string below
json = "{}"
# create an instance of RefundCandidatesResponseDataCandidatesInner from a JSON string
refund_candidates_response_data_candidates_inner_instance = RefundCandidatesResponseDataCandidatesInner.from_json(json)
# print the JSON string representation of the object
print(RefundCandidatesResponseDataCandidatesInner.to_json())

# convert the object into a dict
refund_candidates_response_data_candidates_inner_dict = refund_candidates_response_data_candidates_inner_instance.to_dict()
# create an instance of RefundCandidatesResponseDataCandidatesInner from a dict
refund_candidates_response_data_candidates_inner_from_dict = RefundCandidatesResponseDataCandidatesInner.from_dict(refund_candidates_response_data_candidates_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



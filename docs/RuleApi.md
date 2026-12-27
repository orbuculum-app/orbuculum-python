# orbuculum_client.RuleApi

All URIs are relative to *https://orbuculum.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**confirm_rule**](RuleApi.md#confirm_rule) | **POST** /api/rule/confirm | Confirm a draft rule with a precedence choice
[**get_rule**](RuleApi.md#get_rule) | **GET** /api/rule/get | Get a rule with all its versions
[**list_rules**](RuleApi.md#list_rules) | **GET** /api/rule/list | List the rules of the workspace
[**remember_rule**](RuleApi.md#remember_rule) | **POST** /api/rule/remember | Remember a rule as a draft
[**retire_rule**](RuleApi.md#retire_rule) | **POST** /api/rule/retire | Retire a rule
[**rule_offer_counts**](RuleApi.md#rule_offer_counts) | **GET** /api/rule/offer-counts | Counts of rule-offer outcomes
[**rule_offer_outcome**](RuleApi.md#rule_offer_outcome) | **POST** /api/rule/offer-outcome | Store the outcome of a rule offer
[**rule_repeats**](RuleApi.md#rule_repeats) | **GET** /api/rule/repeats | The caller&#39;s repeated corrections
[**select_rules**](RuleApi.md#select_rules) | **POST** /api/rule/select | Select the rules that apply to a turn
[**update_rule**](RuleApi.md#update_rule) | **POST** /api/rule/update | Edit a rule: add a new version


# **confirm_rule**
> ConfirmRule200Response confirm_rule(confirm_rule_request)

Confirm a draft rule with a precedence choice

Activates a draft. When it conflicts with active rules, prevails decides: "this" activates it and retires the conflicting rules (their prevailed_by_rule_id is this rule); "existing" retires the draft (its prevailed_by_rule_id is the lowest conflicting rule); absent refuses with 409 and nothing changes.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.confirm_rule200_response import ConfirmRule200Response
from orbuculum_client.models.confirm_rule_request import ConfirmRuleRequest
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.RuleApi(api_client)
    confirm_rule_request = orbuculum_client.ConfirmRuleRequest() # ConfirmRuleRequest | 

    try:
        # Confirm a draft rule with a precedence choice
        api_response = api_instance.confirm_rule(confirm_rule_request)
        print("The response of RuleApi->confirm_rule:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RuleApi->confirm_rule: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **confirm_rule_request** | [**ConfirmRuleRequest**](ConfirmRuleRequest.md)|  | 

### Return type

[**ConfirmRule200Response**](ConfirmRule200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The rule, now active (or retired for \&quot;existing\&quot;), and the conflicts the call found |  -  |
**400** | Malformed JSON; id not a positive integer; prevails not null, \&quot;this\&quot; or \&quot;existing\&quot; |  -  |
**401** | Unauthorized |  -  |
**403** | No access to this workspace, or a workspace rule without full access; nothing changes |  -  |
**404** | Rule not found (another member&#39;s personal rule included) |  -  |
**405** | Method not allowed |  -  |
**409** | The rule is not a draft; or it conflicts with active rules and prevails is absent — it stays a draft. &#x60;conflicts&#x60; is present only for a conflict refusal. |  -  |
**500** | Internal server error; nothing changes |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_rule**
> GetRule200Response get_rule(workspace_id, id)

Get a rule with all its versions

The rule with its version in force and every version in ascending order. Another member's personal rule does not exist for the caller (404).

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.get_rule200_response import GetRule200Response
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.RuleApi(api_client)
    workspace_id = 7 # int | Workspace ID
    id = 31 # int | Rule ID

    try:
        # Get a rule with all its versions
        api_response = api_instance.get_rule(workspace_id, id)
        print("The response of RuleApi->get_rule:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RuleApi->get_rule: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID | 
 **id** | **int**| Rule ID | 

### Return type

[**GetRule200Response**](GetRule200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The rule and its versions |  -  |
**400** | workspace_id missing, or id not a positive integer |  -  |
**401** | Unauthorized |  -  |
**403** | The caller is not a member of this workspace |  -  |
**404** | Rule not found (another member&#39;s personal rule included) |  -  |
**405** | Method not allowed |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_rules**
> ListRules200Response list_rules(workspace_id, status=status, page=page, per_page=per_page)

List the rules of the workspace

One page of the rules the caller may see: workspace rules and the caller's own personal rules (another member's personal rule never appears), filtered by status, in ascending id order. Each item is the rule as get returns it, without its version history.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.list_rules200_response import ListRules200Response
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.RuleApi(api_client)
    workspace_id = 7 # int | Workspace ID
    status = 'draft,active' # str | Comma-separated statuses to list, any of draft, active, retired; omit or empty for draft,active (optional) (default to 'draft,active')
    page = 1 # int | Page number, from 1; a smaller value is read as 1 (optional) (default to 1)
    per_page = 20 # int | Items per page; clamped to 1..100 (optional) (default to 20)

    try:
        # List the rules of the workspace
        api_response = api_instance.list_rules(workspace_id, status=status, page=page, per_page=per_page)
        print("The response of RuleApi->list_rules:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RuleApi->list_rules: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID | 
 **status** | **str**| Comma-separated statuses to list, any of draft, active, retired; omit or empty for draft,active | [optional] [default to &#39;draft,active&#39;]
 **page** | **int**| Page number, from 1; a smaller value is read as 1 | [optional] [default to 1]
 **per_page** | **int**| Items per page; clamped to 1..100 | [optional] [default to 20]

### Return type

[**ListRules200Response**](ListRules200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | One page of rules |  -  |
**400** | workspace_id missing, or status not a comma-separated list of draft, active, retired |  -  |
**401** | Unauthorized |  -  |
**403** | The caller is not a member of this workspace |  -  |
**405** | Method not allowed |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **remember_rule**
> RememberRule201Response remember_rule(remember_rule_request)

Remember a rule as a draft

Creates a rule with status `draft` and version 1 from the owner's wording (stored byte-exact) and its structured part, and lists the active rules it conflicts with (same class and owner, same scope, same type, different action). A `workspace` rule needs full access; a `personal` rule belongs to the caller. The draft has no effect until confirmRule.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.remember_rule201_response import RememberRule201Response
from orbuculum_client.models.remember_rule_request import RememberRuleRequest
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.RuleApi(api_client)
    remember_rule_request = orbuculum_client.RememberRuleRequest() # RememberRuleRequest | 

    try:
        # Remember a rule as a draft
        api_response = api_instance.remember_rule(remember_rule_request)
        print("The response of RuleApi->remember_rule:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RuleApi->remember_rule: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **remember_rule_request** | [**RememberRuleRequest**](RememberRuleRequest.md)|  | 

### Return type

[**RememberRule201Response**](RememberRule201Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | The draft rule and the active rules it conflicts with |  -  |
**400** | Malformed JSON; class, verbatim, structured or source_message_id invalid; a scope id not found in this workspace |  -  |
**401** | Unauthorized |  -  |
**403** | No access to this workspace, or a workspace rule without full access; nothing is written |  -  |
**405** | Method not allowed |  -  |
**500** | Internal server error; nothing is written |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **retire_rule**
> RetireRule200Response retire_rule(retire_rule_request)

Retire a rule

Sets a draft or active rule to `retired`; selection no longer returns it, and its versions stay readable through getRule. Retired is terminal.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.retire_rule200_response import RetireRule200Response
from orbuculum_client.models.retire_rule_request import RetireRuleRequest
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.RuleApi(api_client)
    retire_rule_request = orbuculum_client.RetireRuleRequest() # RetireRuleRequest | 

    try:
        # Retire a rule
        api_response = api_instance.retire_rule(retire_rule_request)
        print("The response of RuleApi->retire_rule:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RuleApi->retire_rule: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **retire_rule_request** | [**RetireRuleRequest**](RetireRuleRequest.md)|  | 

### Return type

[**RetireRule200Response**](RetireRule200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The retired rule |  -  |
**400** | Malformed JSON; id not a positive integer |  -  |
**401** | Unauthorized |  -  |
**403** | No access to this workspace, or a workspace rule without full access; nothing changes |  -  |
**404** | Rule not found (another member&#39;s personal rule included) |  -  |
**405** | Method not allowed |  -  |
**409** | Rule is already retired |  -  |
**500** | Internal server error; nothing changes |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **rule_offer_counts**
> RuleOfferCounts200Response rule_offer_counts(workspace_id=workspace_id)

Counts of rule-offer outcomes

System administrator only (manageProjectsAndUsers), with or without workspace_id; membership of the workspace is not required. The numbers of offered, accepted and declined outcomes stored by POST /api/rule/offer-outcome: of one workspace with workspace_id (zeros when it has none), else the total over all workspaces. The share of accepted offers is accepted / offered.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.rule_offer_counts200_response import RuleOfferCounts200Response
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.RuleApi(api_client)
    workspace_id = 7 # int | The workspace whose counts to read; without it, the total over all workspaces. System administrator only; membership is not required. (optional)

    try:
        # Counts of rule-offer outcomes
        api_response = api_instance.rule_offer_counts(workspace_id=workspace_id)
        print("The response of RuleApi->rule_offer_counts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RuleApi->rule_offer_counts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| The workspace whose counts to read; without it, the total over all workspaces. System administrator only; membership is not required. | [optional] 

### Return type

[**RuleOfferCounts200Response**](RuleOfferCounts200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The counts |  -  |
**400** | workspace_id present but not a positive integer |  -  |
**401** | Unauthorized |  -  |
**403** | The caller is not the system administrator, with or without workspace_id; or: Not allowed with a client connection token |  -  |
**404** | Workspace not found |  -  |
**405** | Method not allowed |  -  |
**500** | Database error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **rule_offer_outcome**
> RuleOfferOutcome201Response rule_offer_outcome(rule_offer_outcome_request)

Store the outcome of a rule offer

Appends one outcome (offered, accepted, declined) of an offer made to the caller from a repeat, with its time, and counts it for the workspace. An accepted or declined outcome keeps that exact attribute, field and value out of the caller's repeats in every later conversation; another value for the same attribute stays offerable, and offered excludes nothing. A comment is stored normalised (lower case, outer spaces trimmed, inner runs of white space as one space).

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.rule_offer_outcome201_response import RuleOfferOutcome201Response
from orbuculum_client.models.rule_offer_outcome_request import RuleOfferOutcomeRequest
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.RuleApi(api_client)
    rule_offer_outcome_request = orbuculum_client.RuleOfferOutcomeRequest() # RuleOfferOutcomeRequest | 

    try:
        # Store the outcome of a rule offer
        api_response = api_instance.rule_offer_outcome(rule_offer_outcome_request)
        print("The response of RuleApi->rule_offer_outcome:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RuleApi->rule_offer_outcome: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **rule_offer_outcome_request** | [**RuleOfferOutcomeRequest**](RuleOfferOutcomeRequest.md)|  | 

### Return type

[**RuleOfferOutcome201Response**](RuleOfferOutcome201Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | The stored outcome |  -  |
**400** | Malformed JSON, or workspace_id missing |  -  |
**401** | Unauthorized |  -  |
**403** | The caller is not a member of this workspace |  -  |
**404** | Workspace not found |  -  |
**405** | Method not allowed |  -  |
**422** | attribute_kind, account_id, comment, field, value or outcome invalid; nothing is stored |  -  |
**500** | Database error; nothing is stored |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **rule_repeats**
> RuleRepeats200Response rule_repeats(workspace_id)

The caller's repeated corrections

The corrections the caller made twice or more: the same field set to the same value on two or more records that share an attribute (an account on the side the edits left unchanged, or the normalised comment). Read from the change sets of the caller's own edits that a person made: in the web interface or through the bot; edits by any other client (API, MCP, chatbot, import) are not corrections. A change of done is not a correction: a planned record becoming completed is the payment itself. Created records, edits in an undone change set and undo edits are not corrections. A repeat is left out when a later edit of the same attribute and field set another value, when the caller accepted or declined it (POST /api/rule/offer-outcome), when fewer than two records the caller may view still hold the value, or when one active rule visible to the caller already sets it on all of them. Newest first: by the latest edit of the repeat, then attribute kind, then attribute.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.rule_repeats200_response import RuleRepeats200Response
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.RuleApi(api_client)
    workspace_id = 7 # int | Workspace ID

    try:
        # The caller's repeated corrections
        api_response = api_instance.rule_repeats(workspace_id)
        print("The response of RuleApi->rule_repeats:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RuleApi->rule_repeats: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID | 

### Return type

[**RuleRepeats200Response**](RuleRepeats200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The caller&#39;s repeats; an empty list when there is none |  -  |
**400** | workspace_id missing |  -  |
**401** | Unauthorized |  -  |
**403** | The caller is not a member of this workspace |  -  |
**404** | Workspace not found |  -  |
**405** | Method not allowed |  -  |
**500** | Database error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **select_rules**
> SelectRules200Response select_rules(select_rules_request)

Select the rules that apply to a turn

Deterministic by scope keys, no embeddings: every active rule visible to the caller whose version in force has, for each scope key, no value or a value in the request's list for that key (an absent list is empty, so a rule keyed on that dimension does not match), in ascending id order; plus the open conflicts — drafts conflicting with a returned rule.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.select_rules200_response import SelectRules200Response
from orbuculum_client.models.select_rules_request import SelectRulesRequest
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.RuleApi(api_client)
    select_rules_request = orbuculum_client.SelectRulesRequest() # SelectRulesRequest | 

    try:
        # Select the rules that apply to a turn
        api_response = api_instance.select_rules(select_rules_request)
        print("The response of RuleApi->select_rules:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RuleApi->select_rules: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **select_rules_request** | [**SelectRulesRequest**](SelectRulesRequest.md)|  | 

### Return type

[**SelectRules200Response**](SelectRules200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The applicable rules and the open conflicts |  -  |
**400** | Malformed JSON; a list not an array of positive integers; operation_types not an array of known operation types |  -  |
**401** | Unauthorized |  -  |
**403** | The caller is not a member of this workspace |  -  |
**405** | Method not allowed |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_rule**
> UpdateRule200Response update_rule(update_rule_request)

Edit a rule: add a new version

Inserts version N+1 with the given verbatim and structured; earlier versions are never changed. A draft stays a draft and the response lists its conflicts. On an active rule the new version is in force at once, behind the conflict gate: a conflict refuses with 409 unless prevails is "this", which retires the conflicting rules. A rollback is an update that carries an older version's verbatim and structured: it creates a new version, and every earlier version stays readable through getRule.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.update_rule200_response import UpdateRule200Response
from orbuculum_client.models.update_rule_request import UpdateRuleRequest
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.RuleApi(api_client)
    update_rule_request = orbuculum_client.UpdateRuleRequest() # UpdateRuleRequest | 

    try:
        # Edit a rule: add a new version
        api_response = api_instance.update_rule(update_rule_request)
        print("The response of RuleApi->update_rule:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RuleApi->update_rule: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_rule_request** | [**UpdateRuleRequest**](UpdateRuleRequest.md)|  | 

### Return type

[**UpdateRule200Response**](UpdateRule200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The rule with its new version, and the active rules the new version conflicts with |  -  |
**400** | Malformed JSON; id not a positive integer; verbatim, structured, source_message_id or prevails invalid; a scope id not found in this workspace |  -  |
**401** | Unauthorized |  -  |
**403** | No access to this workspace, or a workspace rule without full access; nothing is written |  -  |
**404** | Rule not found (another member&#39;s personal rule included) |  -  |
**405** | Method not allowed |  -  |
**409** | The rule is retired; or it is active, the new version conflicts and prevails is not \&quot;this\&quot; — no version is written. &#x60;conflicts&#x60; is present only for a conflict refusal. |  -  |
**500** | Internal server error; nothing is written |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


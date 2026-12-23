# orbuculum_client.BotConversationApi

All URIs are relative to *https://orbuculum.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**append_bot_turn**](BotConversationApi.md#append_bot_turn) | **POST** /api/bot-conversation/append | Append a turn to a bot conversation
[**delete_bot_conversation**](BotConversationApi.md#delete_bot_conversation) | **POST** /api/bot-conversation/delete | Delete a bot conversation
[**get_bot_conversation**](BotConversationApi.md#get_bot_conversation) | **GET** /api/bot-conversation/get | Read a bot conversation
[**get_bot_usage**](BotConversationApi.md#get_bot_usage) | **GET** /api/bot-conversation/usage | The user&#39;s bot usage totals per UTC day and model


# **append_bot_turn**
> AppendBotTurn201Response append_bot_turn(bot_turn_append_request)

Append a turn to a bot conversation

Stores one turn of the chat bot under the JWT user, in the workspace's conversation `conversation_id`. Only the chatbot v2 server may append: the request must carry its credential in X-Orbuculum-Bot-Key beside the user's Bearer JWT, else 403 before the body is judged. A row is one message: the user's message, or one model call's answer with its tool calls, model and usage. The author is the JWT user. `text`, `error` and every tool call are stored with secrets replaced by `[redacted]`: values under a secret-named key (api key, password, secret, token, authorization, cookie, private key, connection key), Bearer tokens, JWTs, `sk-` keys, labelled `password=`/`token:` values and the server's own credentials; a tool call string that is JSON text is stored re-encoded compactly. The answer shows what was kept. A conversation that already holds another user's turn in this workspace answers 409. `usage` requires `model` and adds its counts to the user's usage totals of the UTC day (GET /api/bot-conversation/usage); the totals are never lowered, not even by a delete. Send the change set id in `change_set_id`, not as the X-Orbuculum-Change-Set header.

### Example

* Api Key Authentication (botServerKey):
* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.append_bot_turn201_response import AppendBotTurn201Response
from orbuculum_client.models.bot_turn_append_request import BotTurnAppendRequest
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

# Configure API key authorization: botServerKey
configuration.api_key['botServerKey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['botServerKey'] = 'Bearer'

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.BotConversationApi(api_client)
    bot_turn_append_request = orbuculum_client.BotTurnAppendRequest() # BotTurnAppendRequest | 

    try:
        # Append a turn to a bot conversation
        api_response = api_instance.append_bot_turn(bot_turn_append_request)
        print("The response of BotConversationApi->append_bot_turn:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BotConversationApi->append_bot_turn: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **bot_turn_append_request** | [**BotTurnAppendRequest**](BotTurnAppendRequest.md)|  | 

### Return type

[**AppendBotTurn201Response**](AppendBotTurn201Response.md)

### Authorization

[botServerKey](../README.md#botServerKey), [bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | The stored turn, as kept (redacted) |  -  |
**400** | Malformed JSON, or workspace_id missing |  -  |
**401** | Invalid or missing JWT |  -  |
**403** | No access to the workspace, or &#x60;Bot attestation required&#x60; (no bot key, a wrong key, or the MCP key) |  -  |
**404** | Workspace not found |  -  |
**405** | Method not allowed |  -  |
**409** | &#x60;Conversation belongs to another user&#x60; |  -  |
**422** | A field rule fails (&#x60;Invalid bot turn&#x60;, &#x60;details&#x60; names each field), or &#x60;usage requires model&#x60; |  -  |
**500** | Database error, including a failed usage rollup |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_bot_conversation**
> DeleteBotConversation200Response delete_bot_conversation(delete_bot_conversation_request)

Delete a bot conversation

Deletes every turn of the conversation in this workspace. Postings, change sets and the usage totals stay. Only its author deletes it: a conversation with any turn of another user answers 403, the workspace owner included.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.delete_bot_conversation200_response import DeleteBotConversation200Response
from orbuculum_client.models.delete_bot_conversation_request import DeleteBotConversationRequest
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
    api_instance = orbuculum_client.BotConversationApi(api_client)
    delete_bot_conversation_request = orbuculum_client.DeleteBotConversationRequest() # DeleteBotConversationRequest | 

    try:
        # Delete a bot conversation
        api_response = api_instance.delete_bot_conversation(delete_bot_conversation_request)
        print("The response of BotConversationApi->delete_bot_conversation:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BotConversationApi->delete_bot_conversation: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **delete_bot_conversation_request** | [**DeleteBotConversationRequest**](DeleteBotConversationRequest.md)|  | 

### Return type

[**DeleteBotConversation200Response**](DeleteBotConversation200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The conversation was deleted |  -  |
**400** | Malformed JSON, or workspace_id missing |  -  |
**401** | Invalid or missing JWT |  -  |
**403** | No access to the workspace, or &#x60;Only the author deletes this conversation&#x60; |  -  |
**404** | Workspace not found, or &#x60;Conversation not found&#x60; |  -  |
**405** | Method not allowed |  -  |
**422** | conversation_id missing or invalid |  -  |
**500** | Database error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_bot_conversation**
> GetBotConversation200Response get_bot_conversation(workspace_id, conversation_id)

Read a bot conversation

Returns every turn of the conversation in append order. Only its author reads it: a conversation with any turn of another user answers 403, the workspace owner included.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.get_bot_conversation200_response import GetBotConversation200Response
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
    api_instance = orbuculum_client.BotConversationApi(api_client)
    workspace_id = 7 # int | Workspace ID
    conversation_id = 'tg-chat-42-0001' # str | Conversation ID, 1-128 characters

    try:
        # Read a bot conversation
        api_response = api_instance.get_bot_conversation(workspace_id, conversation_id)
        print("The response of BotConversationApi->get_bot_conversation:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BotConversationApi->get_bot_conversation: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID | 
 **conversation_id** | **str**| Conversation ID, 1-128 characters | 

### Return type

[**GetBotConversation200Response**](GetBotConversation200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The conversation&#39;s turns |  -  |
**400** | workspace_id missing |  -  |
**401** | Invalid or missing JWT |  -  |
**403** | No access to the workspace, or &#x60;Only the author reads this conversation&#x60; |  -  |
**404** | Workspace not found, or &#x60;Conversation not found&#x60; |  -  |
**405** | Method not allowed |  -  |
**422** | conversation_id missing or invalid |  -  |
**500** | Database error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_bot_usage**
> GetBotUsage200Response get_bot_usage(date_from=date_from, date_to=date_to)

The user's bot usage totals per UTC day and model

Returns the JWT user's token counts of bot turns, summed per UTC day and model across workspaces, for the bot's spending ceiling. A day with no use has no row. The totals are never lowered: deleting a conversation and the retention purge keep them. No workspace_id is needed.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.get_bot_usage200_response import GetBotUsage200Response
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
    api_instance = orbuculum_client.BotConversationApi(api_client)
    date_from = 'Tue Dec 01 00:00:00 UTC 2026' # date | First UTC day, YYYY-MM-DD; default today (optional)
    date_to = 'Wed Dec 23 00:00:00 UTC 2026' # date | Last UTC day, YYYY-MM-DD; default today (optional)

    try:
        # The user's bot usage totals per UTC day and model
        api_response = api_instance.get_bot_usage(date_from=date_from, date_to=date_to)
        print("The response of BotConversationApi->get_bot_usage:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BotConversationApi->get_bot_usage: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **date_from** | **date**| First UTC day, YYYY-MM-DD; default today | [optional] 
 **date_to** | **date**| Last UTC day, YYYY-MM-DD; default today | [optional] 

### Return type

[**GetBotUsage200Response**](GetBotUsage200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The usage rows, ordered by day then model |  -  |
**401** | Invalid or missing JWT |  -  |
**405** | Method not allowed |  -  |
**422** | A date is not a valid YYYY-MM-DD, or date_from is after date_to |  -  |
**500** | Database error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


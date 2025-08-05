
# Attio API Python SDK

## Overview
attio-api (2.0.0)

#### Synchronous Client

```python
from attio_api_py import Client
from os import getenv

client = Client(oauth_token=getenv("API_TOKEN"))
```

#### Asynchronous Client

```python
from attio_api_py import AsyncClient
from os import getenv

client = AsyncClient(oauth_token=getenv("API_TOKEN"))
```

## Module Documentation and Snippets

### [v2.attributes](attio_api_py/resources/v2/attributes/README.md)

* [create](attio_api_py/resources/v2/attributes/README.md#create) - Create an attribute
* [get](attio_api_py/resources/v2/attributes/README.md#get) - Get an attribute
* [list](attio_api_py/resources/v2/attributes/README.md#list) - List attributes
* [patch](attio_api_py/resources/v2/attributes/README.md#patch) - Update an attribute

### [v2.attributes.options](attio_api_py/resources/v2/attributes/options/README.md)

* [create](attio_api_py/resources/v2/attributes/options/README.md#create) - Create a select option
* [list](attio_api_py/resources/v2/attributes/options/README.md#list) - List select options
* [patch](attio_api_py/resources/v2/attributes/options/README.md#patch) - Update a select option

### [v2.attributes.statuses](attio_api_py/resources/v2/attributes/statuses/README.md)

* [create](attio_api_py/resources/v2/attributes/statuses/README.md#create) - Create a status
* [list](attio_api_py/resources/v2/attributes/statuses/README.md#list) - List statuses
* [patch](attio_api_py/resources/v2/attributes/statuses/README.md#patch) - Update a status

### [v2.comments](attio_api_py/resources/v2/comments/README.md)

* [create](attio_api_py/resources/v2/comments/README.md#create) - Create a comment
* [delete](attio_api_py/resources/v2/comments/README.md#delete) - Delete a comment
* [get](attio_api_py/resources/v2/comments/README.md#get) - Get a comment

### [v2.lists](attio_api_py/resources/v2/lists/README.md)

* [create](attio_api_py/resources/v2/lists/README.md#create) - Create a list
* [get](attio_api_py/resources/v2/lists/README.md#get) - Get a list
* [list](attio_api_py/resources/v2/lists/README.md#list) - List all lists
* [patch](attio_api_py/resources/v2/lists/README.md#patch) - Update a list

### [v2.lists.entries](attio_api_py/resources/v2/lists/entries/README.md)

* [create](attio_api_py/resources/v2/lists/entries/README.md#create) - Create an entry (add record to list)
* [delete](attio_api_py/resources/v2/lists/entries/README.md#delete) - Delete a list entry
* [get](attio_api_py/resources/v2/lists/entries/README.md#get) - Get a list entry
* [patch](attio_api_py/resources/v2/lists/entries/README.md#patch) - Update a list entry (append multiselect values)
* [update](attio_api_py/resources/v2/lists/entries/README.md#update) - Assert a list entry by parent
* [update_1](attio_api_py/resources/v2/lists/entries/README.md#update_1) - Update a list entry (overwrite multiselect values)

### [v2.lists.entries.attributes.values](attio_api_py/resources/v2/lists/entries/attributes/values/README.md)

* [list](attio_api_py/resources/v2/lists/entries/attributes/values/README.md#list) - List attribute values for a list entry

### [v2.lists.entries.query](attio_api_py/resources/v2/lists/entries/query/README.md)

* [create](attio_api_py/resources/v2/lists/entries/query/README.md#create) - List entries

### [v2.meetings](attio_api_py/resources/v2/meetings/README.md)

* [get](attio_api_py/resources/v2/meetings/README.md#get) - Get a meeting
* [list](attio_api_py/resources/v2/meetings/README.md#list) - List meetings

### [v2.notes](attio_api_py/resources/v2/notes/README.md)

* [create](attio_api_py/resources/v2/notes/README.md#create) - Create a note
* [delete](attio_api_py/resources/v2/notes/README.md#delete) - Delete a note
* [get](attio_api_py/resources/v2/notes/README.md#get) - Get a note
* [list](attio_api_py/resources/v2/notes/README.md#list) - List notes

### [v2.objects](attio_api_py/resources/v2/objects/README.md)

* [create](attio_api_py/resources/v2/objects/README.md#create) - Create an object
* [get](attio_api_py/resources/v2/objects/README.md#get) - Get an object
* [list](attio_api_py/resources/v2/objects/README.md#list) - List objects
* [patch](attio_api_py/resources/v2/objects/README.md#patch) - Update an object

### [v2.objects.records](attio_api_py/resources/v2/objects/records/README.md)

* [create](attio_api_py/resources/v2/objects/records/README.md#create) - Create a record
* [delete](attio_api_py/resources/v2/objects/records/README.md#delete) - Delete a record
* [get](attio_api_py/resources/v2/objects/records/README.md#get) - Get a record
* [patch](attio_api_py/resources/v2/objects/records/README.md#patch) - Update a record (append multiselect values)
* [update](attio_api_py/resources/v2/objects/records/README.md#update) - Assert a record
* [update_1](attio_api_py/resources/v2/objects/records/README.md#update_1) - Update a record (overwrite multiselect values)

### [v2.objects.records.attributes.values](attio_api_py/resources/v2/objects/records/attributes/values/README.md)

* [list](attio_api_py/resources/v2/objects/records/attributes/values/README.md#list) - List record attribute values

### [v2.objects.records.entries](attio_api_py/resources/v2/objects/records/entries/README.md)

* [list](attio_api_py/resources/v2/objects/records/entries/README.md#list) - List record entries

### [v2.objects.records.query](attio_api_py/resources/v2/objects/records/query/README.md)

* [create](attio_api_py/resources/v2/objects/records/query/README.md#create) - List records

### [v2.self](attio_api_py/resources/v2/self/README.md)

* [list](attio_api_py/resources/v2/self/README.md#list) - Identify

### [v2.tasks](attio_api_py/resources/v2/tasks/README.md)

* [create](attio_api_py/resources/v2/tasks/README.md#create) - Create a task
* [delete](attio_api_py/resources/v2/tasks/README.md#delete) - Delete a task
* [get](attio_api_py/resources/v2/tasks/README.md#get) - Get a task
* [list](attio_api_py/resources/v2/tasks/README.md#list) - List tasks
* [patch](attio_api_py/resources/v2/tasks/README.md#patch) - Update a task

### [v2.threads](attio_api_py/resources/v2/threads/README.md)

* [get](attio_api_py/resources/v2/threads/README.md#get) - Get a thread
* [list](attio_api_py/resources/v2/threads/README.md#list) - List threads

### [v2.webhooks](attio_api_py/resources/v2/webhooks/README.md)

* [create](attio_api_py/resources/v2/webhooks/README.md#create) - Create a webhook
* [delete](attio_api_py/resources/v2/webhooks/README.md#delete) - Delete a webhook
* [get](attio_api_py/resources/v2/webhooks/README.md#get) - Get a webhook
* [list](attio_api_py/resources/v2/webhooks/README.md#list) - List webhooks
* [patch](attio_api_py/resources/v2/webhooks/README.md#patch) - Update a webhook

### [v2.workspace_members](attio_api_py/resources/v2/workspace_members/README.md)

* [get](attio_api_py/resources/v2/workspace_members/README.md#get) - Get a workspace member
* [list](attio_api_py/resources/v2/workspace_members/README.md#list) - List workspace members

<!-- MODULE DOCS END -->

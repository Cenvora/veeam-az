from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.azure_storage_item import AzureStorageItem
from ...models.problem_details_400 import ProblemDetails400
from ...models.problem_details_401 import ProblemDetails401
from ...models.problem_details_403 import ProblemDetails403
from ...models.problem_details_404 import ProblemDetails404
from ...types import UNSET, Response


def _get_kwargs(
    azure_storage_id: str,
    container_name: str,
    folder_name: str,
    *,
    account_id: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["accountId"] = account_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v9/cloudInfrastructure/storageAccounts/{azure_storage_id}/containers/{container_name}/folders/{folder_name}".format(
            azure_storage_id=quote(str(azure_storage_id), safe=""),
            container_name=quote(str(container_name), safe=""),
            folder_name=quote(str(folder_name), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    AzureStorageItem
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails404
    | None
):
    if response.status_code == 200:
        response_200 = AzureStorageItem.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ProblemDetails400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ProblemDetails401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ProblemDetails403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ProblemDetails404.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    AzureStorageItem
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails404
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    azure_storage_id: str,
    container_name: str,
    folder_name: str,
    *,
    client: AuthenticatedClient | Client,
    account_id: str,
) -> Response[
    AzureStorageItem
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails404
]:
    """Get Folder Data

     The HTTP GET request to the `/cloudInfrastructure/storageAccounts/{azureStorageId}/containers/{conta
    inerName}/folders/{folderName}` endpoint retrieves information on a folder with the specified name.

    Args:
        azure_storage_id (str):
        container_name (str):
        folder_name (str):
        account_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AzureStorageItem | ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails404]
    """

    kwargs = _get_kwargs(
        azure_storage_id=azure_storage_id,
        container_name=container_name,
        folder_name=folder_name,
        account_id=account_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    azure_storage_id: str,
    container_name: str,
    folder_name: str,
    *,
    client: AuthenticatedClient | Client,
    account_id: str,
) -> (
    AzureStorageItem
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails404
    | None
):
    """Get Folder Data

     The HTTP GET request to the `/cloudInfrastructure/storageAccounts/{azureStorageId}/containers/{conta
    inerName}/folders/{folderName}` endpoint retrieves information on a folder with the specified name.

    Args:
        azure_storage_id (str):
        container_name (str):
        folder_name (str):
        account_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AzureStorageItem | ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails404
    """

    return sync_detailed(
        azure_storage_id=azure_storage_id,
        container_name=container_name,
        folder_name=folder_name,
        client=client,
        account_id=account_id,
    ).parsed


async def asyncio_detailed(
    azure_storage_id: str,
    container_name: str,
    folder_name: str,
    *,
    client: AuthenticatedClient | Client,
    account_id: str,
) -> Response[
    AzureStorageItem
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails404
]:
    """Get Folder Data

     The HTTP GET request to the `/cloudInfrastructure/storageAccounts/{azureStorageId}/containers/{conta
    inerName}/folders/{folderName}` endpoint retrieves information on a folder with the specified name.

    Args:
        azure_storage_id (str):
        container_name (str):
        folder_name (str):
        account_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AzureStorageItem | ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails404]
    """

    kwargs = _get_kwargs(
        azure_storage_id=azure_storage_id,
        container_name=container_name,
        folder_name=folder_name,
        account_id=account_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    azure_storage_id: str,
    container_name: str,
    folder_name: str,
    *,
    client: AuthenticatedClient | Client,
    account_id: str,
) -> (
    AzureStorageItem
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails404
    | None
):
    """Get Folder Data

     The HTTP GET request to the `/cloudInfrastructure/storageAccounts/{azureStorageId}/containers/{conta
    inerName}/folders/{folderName}` endpoint retrieves information on a folder with the specified name.

    Args:
        azure_storage_id (str):
        container_name (str):
        folder_name (str):
        account_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AzureStorageItem | ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails404
    """

    return (
        await asyncio_detailed(
            azure_storage_id=azure_storage_id,
            container_name=container_name,
            folder_name=folder_name,
            client=client,
            account_id=account_id,
        )
    ).parsed

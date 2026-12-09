from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.repository_validate_delete_error_code import (
    RepositoryValidateDeleteErrorCode,
)

T = TypeVar("T", bound="RepositoryValidateDeleteError")


@_attrs_define
class RepositoryValidateDeleteError:
    """Information on each error.

    Attributes:
        message (str): Error message.
        code (RepositoryValidateDeleteErrorCode): Error code.
    """

    message: str
    code: RepositoryValidateDeleteErrorCode
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        code = self.code.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "message": message,
                "code": code,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        message = d.pop("message")

        code = RepositoryValidateDeleteErrorCode(d.pop("code"))

        repository_validate_delete_error = cls(
            message=message,
            code=code,
        )

        repository_validate_delete_error.additional_properties = d
        return repository_validate_delete_error

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

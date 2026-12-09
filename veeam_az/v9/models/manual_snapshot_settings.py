from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tag_from_client import TagFromClient


T = TypeVar("T", bound="ManualSnapshotSettings")


@_attrs_define
class ManualSnapshotSettings:
    """Specifies Azure tags that will be assigned to the snapshots.

    Attributes:
        additional_tags (list[TagFromClient] | None | Unset): Specifies additional Azure tags that will be assigned to
            the snapshots.
        copy_original_tags (bool | Unset): Defines whether to assign to the snapshots tags of virtual disks attached to
            processed Azure VMs. The default value is **true**.
    """

    additional_tags: list[TagFromClient] | None | Unset = UNSET
    copy_original_tags: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        additional_tags: list[dict[str, Any]] | None | Unset
        if isinstance(self.additional_tags, Unset):
            additional_tags = UNSET
        elif isinstance(self.additional_tags, list):
            additional_tags = []
            for additional_tags_type_0_item_data in self.additional_tags:
                additional_tags_type_0_item = additional_tags_type_0_item_data.to_dict()
                additional_tags.append(additional_tags_type_0_item)

        else:
            additional_tags = self.additional_tags

        copy_original_tags = self.copy_original_tags

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if additional_tags is not UNSET:
            field_dict["additionalTags"] = additional_tags
        if copy_original_tags is not UNSET:
            field_dict["copyOriginalTags"] = copy_original_tags

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.tag_from_client import TagFromClient

        d = dict(src_dict)

        def _parse_additional_tags(data: object) -> list[TagFromClient] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                additional_tags_type_0 = []
                _additional_tags_type_0 = data
                for additional_tags_type_0_item_data in _additional_tags_type_0:
                    additional_tags_type_0_item = TagFromClient.from_dict(
                        additional_tags_type_0_item_data
                    )

                    additional_tags_type_0.append(additional_tags_type_0_item)

                return additional_tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TagFromClient] | None | Unset, data)

        additional_tags = _parse_additional_tags(d.pop("additionalTags", UNSET))

        copy_original_tags = d.pop("copyOriginalTags", UNSET)

        manual_snapshot_settings = cls(
            additional_tags=additional_tags,
            copy_original_tags=copy_original_tags,
        )

        return manual_snapshot_settings

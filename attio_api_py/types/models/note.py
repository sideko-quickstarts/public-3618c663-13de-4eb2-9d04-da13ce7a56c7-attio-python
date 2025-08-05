import pydantic
import typing

from .note_created_by_actor import NoteCreatedByActor
from .note_id import NoteId
from .note_tags_item_obj0 import NoteTagsItemObj0
from .note_tags_item_obj1 import NoteTagsItemObj1


class Note(pydantic.BaseModel):
    """
    Note
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    content_markdown: str = pydantic.Field(
        alias="content_markdown",
    )
    """
    The markdown representation of the note content. Supports a subset of markdown features including:
    - Headings (levels 1-3 only with `#`, `##`, `###`)
    - Unordered lists (`-`, `*`, `+`)
    - Ordered lists (`1.`, `2.`, etc.)
    - Text styling: `**bold**`, `*italic*`, `~~strikethrough~~`, `==highlighted==`
    - Links: `[link text](https://example.com)`
    
    Note that note images are not returned as part of the markdown API representation.
    """
    content_plaintext: str = pydantic.Field(
        alias="content_plaintext",
    )
    """
    The plaintext representation of the note content. The line feed character `\n` represents new lines within the note content.
    """
    created_at: str = pydantic.Field(
        alias="created_at",
    )
    """
    When the note was created.
    """
    created_by_actor: NoteCreatedByActor = pydantic.Field(
        alias="created_by_actor",
    )
    """
    The actor that created this note.
    """
    id: NoteId = pydantic.Field(
        alias="id",
    )
    parent_object: str = pydantic.Field(
        alias="parent_object",
    )
    """
    The slug or ID of the parent object the note belongs to.
    """
    parent_record_id: str = pydantic.Field(
        alias="parent_record_id",
    )
    """
    The ID of the parent record the note belongs to.
    """
    tags: typing.List[typing.Union[NoteTagsItemObj0, NoteTagsItemObj1]] = (
        pydantic.Field(
            alias="tags",
        )
    )
    """
    An array of records or workspace members that are @-tagged in the note content.
    """
    title: str = pydantic.Field(
        alias="title",
    )
    """
    The note title. The title is plaintext only and has no formatting.
    """

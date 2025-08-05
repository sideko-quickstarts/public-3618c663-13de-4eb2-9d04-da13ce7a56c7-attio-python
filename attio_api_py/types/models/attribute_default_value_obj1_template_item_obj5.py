import pydantic
import typing_extensions


class AttributeDefaultValueObj1TemplateItemObj5(pydantic.BaseModel):
    """
    AttributeDefaultValueObj1TemplateItemObj5
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    attribute_type: typing_extensions.Literal["email-address"] = pydantic.Field(
        alias="attribute_type",
    )
    """
    The attribute type of the value.
    """
    email_address: str = pydantic.Field(
        alias="email_address",
    )
    email_domain: str = pydantic.Field(
        alias="email_domain",
    )
    email_local_specifier: str = pydantic.Field(
        alias="email_local_specifier",
    )
    email_root_domain: str = pydantic.Field(
        alias="email_root_domain",
    )
    original_email_address: str = pydantic.Field(
        alias="original_email_address",
    )

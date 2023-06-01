SELECT
        lpa.id AS lpa_id,
        b.biz_id,
        COALESCE(b.biz_name, "") AS biz_name,
        lpa.location_id,
        COALESCE(bl.biz_location_nickname, "") AS location_name,
        COALESCE(lpa.external_id, "") AS channel_id,
        COALESCE(op.name, "") AS channel_name,
        COALESCE(lpa.go_live_dt, "") AS go_live_date,
        COALESCE(lpa.outlet_url, "") AS platform_outlet_url,
        COALESCE(b.country, "") AS country,
        lpa.state,
        COALESCE(lpa.created, "") AS created,
        COALESCE(lpa.updated, "") AS updated
FROM
        common_locationplatformassociation AS lpa
        LEFT JOIN common_bizorderingplatform AS bop ON lpa.biz_platform_id = bop.id
        LEFT JOIN common_biz AS b ON bop.biz_id = b.biz_id
        LEFT JOIN common_orderingplatform AS op ON op.id = bop.platform_id
        LEFT JOIN common_bizlocation AS bl ON lpa.location_id = bl.biz_location_id
WHERE
b.biz_id in (
    SELECT t.biz_id FROM (
        SELECT
            biz_id,
            biz_name,
            biz_feature_level & 1 AS active,
            biz_feature_level & 16 AS hub_enabled,
            country
        FROM common_biz
    ) AS t
    WHERE t.active != 0
    AND t.hub_enabled != 0
    AND t.country in ('United Kingdom', 'UAE', 'Bahrain', 'Saudi Arabia',
                      'Egypt', 'Kuwait', 'Qatar', 'Oman')
)
{filters}
ORDER BY lpa.id
{limit}

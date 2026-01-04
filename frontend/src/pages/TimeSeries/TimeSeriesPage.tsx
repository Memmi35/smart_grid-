import { Typography, Box, Card, CardContent } from '@mui/material';

export default function TimeSeriesPage() {
  return (
    <Box>
      <Typography variant="h4" gutterBottom fontWeight="bold">
        Time Series Analysis
      </Typography>
      <Card>
        <CardContent>
          <Typography variant="body1">
            Interactive time series charts for TOUR_A and TOUR_C systems will be displayed here.
            Features include zoom, pan, multi-parameter comparison, and data export.
          </Typography>
        </CardContent>
      </Card>
    </Box>
  );
}

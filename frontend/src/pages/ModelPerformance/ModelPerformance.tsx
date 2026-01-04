import { Typography, Box, Card, CardContent } from '@mui/material';

export default function ModelPerformance() {
  return (
    <Box>
      <Typography variant="h4" gutterBottom fontWeight="bold">
        Model Performance
      </Typography>
      <Card>
        <CardContent>
          <Typography variant="body1">
            LSTM vs GRU model comparison, feature-by-feature accuracy metrics, and performance visualizations will be displayed here.
          </Typography>
        </CardContent>
      </Card>
    </Box>
  );
}

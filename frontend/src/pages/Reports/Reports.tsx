import { Typography, Box, Card, CardContent } from '@mui/material';

export default function Reports() {
  return (
    <Box>
      <Typography variant="h4" gutterBottom fontWeight="bold">
        Reports & Export
      </Typography>
      <Card>
        <CardContent>
          <Typography variant="body1">
            Generate custom reports, export data (PDF/Excel/CSV), and schedule automated reports.
          </Typography>
        </CardContent>
      </Card>
    </Box>
  );
}
